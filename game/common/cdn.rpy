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
    import zipfile

    try:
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

    def cdn_pack_url():
        return "%s/content/%d/content.zip" % (cdn_base(), CDN["content"])

    def cdn_dir():
        return os.path.join(config.savedir, "content", "v%d" % CDN["content"])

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

    def cdn_open(name):
        """
        Loader callback: serve a file out of the downloaded content, if it is there.
        Registered last, so a file that ships with the build still wins.
        """

        if CDN is None:
            return None

        path = os.path.join(cdn_dir(), name)

        if os.path.isfile(path):
            return io.open(path, "rb")

        return None

    renpy.loader.file_open_callbacks.append(cdn_open)

    def cdn_bytes(n):
        if n >= 1000000:
            return "%.1f МБ" % (n / 1000000.0)
        return "%.0f КБ" % (n / 1000.0)

    def cdn_progress_text():
        done = cdn_job["done"]
        total = cdn_job["total"]
        if total:
            return "%s из %s" % (cdn_bytes(done), cdn_bytes(total))
        return cdn_bytes(done)

    def cdn_progress_fraction():
        total = cdn_job["total"]
        if total:
            return min(1.0, float(cdn_job["done"]) / total)
        return 0.0

    def cdn_worker(target, tmp):
        """
        Download and unpack the content archive. Runs off the main thread so the
        screen can keep drawing; every step only touches `cdn_job`.
        """

        try:
            cdn_job["status"] = __("получение содержимого")
            request = urllib.request.Request(
                cdn_pack_url(), headers={"User-Agent": "bred/%s" % config.version})
            response = urllib.request.urlopen(request, timeout=30)
            cdn_job["total"] = int(response.headers.get("Content-Length") or 0)

            with io.open(tmp, "wb") as fh:
                while True:
                    chunk = response.read(1 << 20)
                    if not chunk:
                        break
                    fh.write(chunk)
                    cdn_job["done"] += len(chunk)

            cdn_job["status"] = __("распаковка")
            cdn_job["done"] = cdn_job["total"]

            with zipfile.ZipFile(tmp) as archive:
                for member in archive.infolist():
                    name = member.filename
                    if name.startswith("/") or ".." in name.split("/"):
                        continue
                    archive.extract(member, target)

            os.remove(tmp)

            with open(os.path.join(target, ".complete"), "w", encoding="utf-8") as fh:
                fh.write(str(int(time.time())))
            cdn_job["state"] = "done"

        except Exception as exc:
            cdn_job["state"] = "error"
            cdn_job["status"] = "%s" % (exc,)
            print("CDN: content download failed: %r" % (exc,), file=sys.stderr)
            try:
                os.remove(tmp)
            except OSError:
                pass

    def cdn_start():
        """
        Begin the download, or note that there is nothing to do.
        """

        if cdn_ready():
            cdn_job["state"] = "done"
            return

        target = cdn_dir()
        try:
            os.makedirs(target)
        except OSError:
            pass
        cdn_job.update(state="running", done=0, total=0, status=__("соединение"))
        threading.Thread(target=cdn_worker, args=(target, target + ".part"), daemon=True).start()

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

    if cdn_enabled() and not cdn_ready():
        $ cdn_start()
        call screen cdn_fetch

    if cdn_enabled():
        $ threading.Thread(target=cdn_check_update, daemon=True).start()
        $ cdn_update_wait()

    if renpy.has_label("playtest_boot"):
        call playtest_boot

    return
