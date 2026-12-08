## Content from the CDN.
##
## The shipped builds carry the script and the engine, but not a single picture
## or sound: those live in one versioned archive on the web host and are fetched
## once, on the first launch, then kept in the save directory forever. The player
## sees one plain progress line while it downloads — no dialog, no button, nothing
## to dismiss — and every later launch reads straight from the cache. The web build
## never touches this path: the browser already streams `game/` from the same host.

init -60 python:

    import io
    import json
    import os
    import sys
    import threading
    import time

    try:
        import urllib.parse
        import urllib.request
    except ImportError:
        urllib = None

    CDN_CONFIG_PATH = os.path.join(config.gamedir, "cdn.json")

    try:
        with open(CDN_CONFIG_PATH, encoding="utf-8") as _fh:
            CDN = json.load(_fh)
    except Exception:
        CDN = None

    # A staging hook: point the game at another host without rebuilding, so the
    # download path can be tested against a local directory.
    if CDN is not None and os.environ.get("BRED_CDN_BASE"):
        CDN["base"] = os.environ["BRED_CDN_BASE"]

    # Filled in by the download thread; the screen reads it and never touches the
    # network itself, so the progress bar keeps moving while bytes arrive.
    cdn_job = {
        "state": "idle",      # idle / running / done / error
        "done": 0,
        "total": 0,
        "status": "",
    }

    # The content version in use: the number compiled into this build, or a newer
    # one the host advertises. Art and sound change with it; the build does not.
    cdn_content = int(CDN["content"]) if CDN else 0
    cdn_manifest = None         # set of paths from content.json, or None if unknown

    cdn_update = None
    cdn_update_state = "idle"   # idle / running / done
    update_dismissed = ""       # version the player dismissed for this session

    # Mirrored out of `cdn_job` for the screen: text interpolation reads plain
    # names, and `cdn_job[status]` would look up a variable called `status`.
    cdn_status = ""
    cdn_fraction = 0.0
    cdn_percent = "0%"
    cdn_size_line = ""
    cdn_last_percent = -1
    cdn_last_status = ""

    def cdn_enabled():
        return (CDN is not None) and (not renpy.emscripten) and (urllib is not None)

    def cdn_base():
        return CDN["base"].rstrip("/")

    def cdn_file_url(name):
        ## Asset names carry spaces (`bg yan yard night.webp`), and a raw space is not
        ## a legal request target.
        return "%s/content/%d/%s" % (cdn_base(), cdn_content, urllib.parse.quote(name, safe="/"))

    def cdn_manifest_url():
        return "%s/content/%d/content.json" % (cdn_base(), cdn_content)

    def cdn_dir(version=None):
        return os.path.join(config.savedir, "content", "v%d" % (cdn_content if version is None else version))

    def cdn_path(name):
        return os.path.join(cdn_dir(), name)

    def cdn_local():
        """
        True while the artwork sits next to the script. A distribution carries no
        `game/images` — `build.classify` leaves it out of every target except web —
        so the archive is only ever needed where that directory is absent.
        """

        return os.path.isdir(os.path.join(config.gamedir, "images"))

    def cdn_ready():
        if not cdn_enabled():
            return True
        if cdn_local():
            return True
        return os.path.exists(os.path.join(cdn_dir(), ".complete"))

    def cdn_wanted(name):
        """
        True for a picture or a sound the content host is responsible for. The
        manifest narrows it to files that really exist; without one, anything under
        images/ or audio/ is attempted once.
        """

        if not (name.startswith("images/") or name.startswith("audio/")
                or name.startswith("text/")):
            return False
        if cdn_manifest is None:
            return True
        return name in cdn_manifest

    def cdn_fetch(name, timeout=30):
        """
        Pull one file into the cache and hand back its path, or None on failure. The
        `.part` file keeps a broken transfer from looking like a cached asset.
        """

        path = cdn_path(name)
        try:
            os.makedirs(os.path.dirname(path))
        except OSError:
            pass

        tmp = path + ".part"

        try:
            request = urllib.request.Request(
                cdn_file_url(name), headers={"User-Agent": "bred/%s" % config.version})
            with urllib.request.urlopen(request, timeout=timeout) as response:
                with io.open(tmp, "wb") as fh:
                    while True:
                        chunk = response.read(1 << 20)
                        if not chunk:
                            break
                        fh.write(chunk)
            os.replace(tmp, path)
            return path
        except Exception as exc:
            print("CDN: %s failed: %r" % (name, exc), file=sys.stderr)
            try:
                os.remove(tmp)
            except OSError:
                pass
            return None

    def cdn_open(name):
        """
        Loader callback: serve a file out of the content cache, fetching that one
        file when it is missing. Registered last, so a file that ships with the
        build still wins.
        """

        if CDN is None or cdn_local():
            return None

        path = cdn_path(name)

        if os.path.isfile(path):
            return io.open(path, "rb")

        if not cdn_wanted(name):
            return None

        if cdn_fetch(name) is None:
            return None

        try:
            return io.open(path, "rb")
        except OSError:
            return None

    def cdn_load_manifest():
        """
        Read the index of what the host holds for this content version. An empty
        manifest is a valid answer: every asset is then fetched when first asked for.
        """

        global cdn_manifest

        try:
            request = urllib.request.Request(
                cdn_manifest_url(), headers={"User-Agent": "bred/%s" % config.version})
            with urllib.request.urlopen(request, timeout=15) as response:
                index = json.loads(response.read().decode("utf-8"))
            cdn_manifest = set(index.get("files") or [])
        except Exception as exc:
            print("CDN: no manifest, fetching on demand: %r" % (exc,), file=sys.stderr)
            cdn_manifest = set()

        return cdn_manifest

    renpy.loader.file_open_callbacks.append(cdn_open)

    def cdn_bytes(n):
        if n >= 1000000:
            return "%.1f МБ" % (n / 1000000.0)
        return "%.0f КБ" % (n / 1000.0)

    def cdn_progress_text():
        done = cdn_job["done"]
        total = cdn_job["total"]
        if total:
            return "%d из %d" % (done, total)
        return "%d" % done

    def cdn_progress_fraction():
        total = cdn_job["total"]
        if total:
            return min(1.0, float(cdn_job["done"]) / total)
        return 0.0

    def cdn_worker():
        """
        Fill the cache, one file at a time, skipping what is already there. A file
        that fails is skipped: the scene asks for it again through `cdn_open`, and a
        release that only changed four pictures moves four pictures.
        """

        try:
            cdn_job["status"] = __("получение списка")
            files = sorted(cdn_load_manifest())
            cdn_job["total"] = len(files)
            cdn_job["status"] = __("получение содержимого")

            for name in files:
                if not os.path.isfile(cdn_path(name)):
                    cdn_fetch(name)
                cdn_job["done"] += 1

            with open(os.path.join(cdn_dir(), ".complete"), "w", encoding="utf-8") as fh:
                fh.write(str(int(time.time())))
            cdn_job["state"] = "done"

        except Exception as exc:
            cdn_job["state"] = "error"
            cdn_job["status"] = "%s" % (exc,)
            print("CDN: content download failed: %r" % (exc,), file=sys.stderr)

    def cdn_start():
        """
        Begin the download, or note that there is nothing to do.
        """

        if cdn_ready():
            cdn_job["state"] = "done"
            return

        try:
            os.makedirs(cdn_dir())
        except OSError:
            pass

        cdn_job.update(state="running", done=0, total=0, status=__("соединение"))
        threading.Thread(target=cdn_worker, daemon=True).start()

    def cdn_adopt_update():
        """
        Take the content version the host advertises when it is newer than this
        build. Art and sound are then new without the application being replaced.
        """

        global cdn_content

        if not cdn_enabled() or not cdn_update:
            return

        try:
            newest = int(cdn_update.get("content") or 0)
        except (TypeError, ValueError):
            return

        if newest > cdn_content:
            cdn_content = newest

    def cdn_switch(version):
        """
        Move to another content version while the game runs. Pictures already on
        screen keep their own file handles; everything asked for afterwards comes
        from the new version.
        """

        global cdn_content

        try:
            version = int(version)
        except (TypeError, ValueError):
            return False

        if version == cdn_content:
            return False

        cdn_content = version
        cdn_manifest = None
        renpy.free_memory()
        cdn_start()
        return True

    def cdn_poll():
        """
        Called by the screen timer: repaint while the download runs, leave the
        screen when it ends.
        """

        status = cdn_job["status"]
        fraction = cdn_progress_fraction()
        percent = int(fraction * 100 + 0.5)

        if cdn_job["total"]:
            size_line = "%s из %s" % (cdn_bytes(cdn_job["done"]), cdn_bytes(cdn_job["total"]))
        else:
            size_line = cdn_bytes(cdn_job["done"])

        store.cdn_fraction = fraction
        store.cdn_status = status
        store.cdn_percent = "%d%%" % percent
        store.cdn_size_line = size_line

        if cdn_job["state"] != "running":
            renpy.end_interaction(True)
            return

        # A repaint here is a full-screen 1920x1080 redraw on a software renderer,
        # and it starves the download thread on the same interpreter lock. So the
        # screen only redraws when the visible number changes: at most one redraw
        # per percent, which still looks continuous at this size.
        if percent != store.cdn_last_percent or status != store.cdn_last_status:
            store.cdn_last_percent = percent
            store.cdn_last_status = status
            renpy.restart_interaction()

    def cdn_retry():
        cdn_start()

    def cdn_check_update():
        """
        Ask the host which version is current. Runs off the main thread at startup
        and keeps the answer in `cdn_update`, so the version notice can appear as
        soon as the reply lands and never holds up the boot.
        """

        global cdn_update, cdn_update_state

        cdn_update_state = "running"

        try:
            url = cdn_base() + "/updates.json"
            request = urllib.request.Request(url, headers={"User-Agent": "bred/%s" % config.version})
            with urllib.request.urlopen(request, timeout=10) as response:
                cdn_update = json.loads(response.read().decode("utf-8"))
        except Exception:
            cdn_update = None

        cdn_update_state = "done"

    def cdn_version_tuple(text):
        """
        "1.10.2" sorts after "1.9": compare numbers, never the bare strings.
        """

        parts = []
        for piece in str(text or "").split("."):
            digits = "".join(ch for ch in piece if ch.isdigit())
            parts.append(int(digits) if digits else 0)
        while len(parts) < 3:
            parts.append(0)
        return tuple(parts[:3])

    def cdn_platform():
        """
        Which artefact this copy of the game should be updated with.
        """

        if renpy.emscripten:
            return "web"
        if renpy.android:
            return "android"
        if renpy.ios:
            return "ios"
        if sys.platform.startswith("win"):
            return "windows"
        if sys.platform == "darwin":
            return "mac"
        return "linux"

    def cdn_update_release():
        """
        The release note for a version newer than this build, or None.
        """

        if not cdn_update:
            return None
        if cdn_version_tuple(cdn_update.get("version")) <= cdn_version_tuple(config.version):
            return None
        return cdn_update

    def cdn_update_url():
        release = cdn_update_release()
        if release is None:
            return ""
        return release.get(cdn_platform()) or release.get("page") or ""

    def cdn_update_open():
        url = cdn_update_url()
        if not url:
            return
        if renpy.emscripten:
            renpy.emscripten.run_script("window.location.reload();")
            return
        renpy.open_url(url)

    def cdn_update_dismiss():
        release = cdn_update_release()
        store.update_dismissed = (release or {}).get("version", "")

    def cdn_update_wait(timeout=2.0):
        """
        Give the version check a moment to answer before the menu appears. Only
        the first launch pays it: a returning player's splash ends at once, so the
        notice would otherwise arrive after the menu is already drawn.
        """

        if not cdn_enabled():
            return
        end = time.time() + timeout
        while cdn_update_state == "running" and time.time() < end:
            time.sleep(0.05)

    def cdn_update_wanted():
        """
        True while the player should still be told about a newer build.
        """

        release = cdn_update_release()
        if release is None:
            return False
        return release.get("version") != update_dismissed


screen cdn_fetch():

    modal True

    add Solid("#04060a")

    ## Первый запуск: одна полоса, одно число, ни одной кнопки. Всё, что рисуется
    ## здесь, приходит из сборки, а не из архива — иначе экран было бы нечем нарисовать.

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 0

        text "BRED":
            font "fonts/NotoSerif-Regular.ttf"
            size 82
            color "#e9dcbe"
            xalign 0.5

        null height 14

        text _("контейнер · первый запуск"):
            font "fonts/NotoSans-Regular.ttf"
            size 19
            color "#5d7080"
            xalign 0.5

        null height 86

        fixed:
            xsize 760
            ysize 8
            xalign 0.5

            add Solid("#151b23")

            if cdn_fraction > 0.0:
                add Solid("#0099cc") xsize int(760 * cdn_fraction) ysize 8

        null height 30

        frame:
            background None
            xsize 760
            xalign 0.5

            hbox:
                xfill True

                text "[cdn_status]":
                    font "fonts/NotoSans-Regular.ttf"
                    size 20
                    color "#93a4b2"
                    yalign 1.0

                text "[cdn_percent]":
                    font "fonts/NotoSans-Medium.ttf"
                    size 30
                    color "#0099cc"
                    xalign 1.0

        null height 6

        frame:
            background None
            xsize 760
            xalign 0.5

            hbox:
                xfill True

                text "[cdn_size_line]":
                    font "fonts/NotoSans-Regular.ttf"
                    size 16
                    color "#4a5a68"
                    yalign 1.0

                if cdn_job["state"] == "error":
                    textbutton _("повторить"):
                        action Function(cdn_retry)
                        text_size 18
                        text_color "#e9dcbe"
                        text_idle_color "#93a4b2"
                        text_hover_color "#ffffff"
                        xalign 1.0

    timer 0.35 repeat True action Function(cdn_poll)


label splashscreen:

    if cdn_enabled():
        $ threading.Thread(target=cdn_check_update, daemon=True).start()
        $ cdn_update_wait()
        $ cdn_adopt_update()

    if cdn_enabled() and not cdn_ready():
        $ cdn_start()
        call screen cdn_fetch

    if renpy.has_label("playtest_boot"):
        call playtest_boot

    return
