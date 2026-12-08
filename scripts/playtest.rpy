## Playtest harness. Lives outside game/ so it never ships; copy it in to use it:
##
##   cp art/tools/playtest.rpy game/zz_playtest.rpy
##   FW_PLAYTEST=go   ./run.sh   # tunnel branch, boat ending
##   FW_PLAYTEST=stay ./run.sh   # tunnel branch, shore ending
##   rm game/zz_playtest.rpy
##
## Runs the whole story at skip speed so every scene/show/say statement actually
## executes, then prints "PLAYTEST OK" and quits. The entry point is
## `label playtest_boot`, which game/common/cdn.rpy calls from its splashscreen
## after the content archive is in place. This exists because lint does
## not evaluate a say with image attributes — it only checks that images exist —
## which is exactly how a broken Character(image=...) definition shipped once.

init -1 python:
    import os

    ## «all» / «all2» — сквозной прогон всех трёх новелл без человека за клавиатурой:
    ## меню выбирают первый (all) или последний (all2) пункт, ввод имени отдаёт
    ## заглушку, а возврат в контейнер (renpy.full_restart) не перезапускает игру,
    ## иначе сценарий уходит на второй круг.
    if os.environ.get("FW_PLAYTEST") in ("all", "all2"):

        _PT_LAST = os.environ.get("FW_PLAYTEST") == "all2"

        def _pt_menu(items, *a, **k):
            values = [v for (_label, v) in items if v is not None]
            if not values:
                return None
            return values[-1] if _PT_LAST else values[0]

        renpy.display_menu = _pt_menu
        renpy.input = lambda *a, **k: "тест"
        renpy.full_restart = lambda *a, **k: None
        renpy.call_screen = lambda *a, **k: "ad"
        try:
            import renpy.exports.menuexports as _me
            _me.display_menu = _pt_menu
        except Exception as _e:
            print("menu patch failed: %r" % (_e,), flush=True)

screen fw_input_probe(prompt):

    use fw_input(prompt)

    timer 1.2 action Function(renpy.screenshot, "/tmp/field3.png")
    timer 1.8 action Return("наблюдатель")


screen _yan_shot(path):

    timer 1.2 action Function(renpy.screenshot, path)


label playtest_boot:

    if not os.environ.get("FW_PLAYTEST"):
        return

    if os.environ.get("FW_PLAYTEST") == "rt5":
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ config.skipping = "fast"
        $ rt_power = 20
        $ rt_day = 5
        call rt_ch5
        python:
            import sys
            print("RT5 OK ending=%r" % rt_ending, flush=True); sys.stdout.flush()
            renpy.quit()
        return

    if os.environ.get("FW_PLAYTEST") == "yan":
        $ _preferences.text_cps = 0
        $ _preferences.skip_unseen = True
        $ _preferences.transitions = 0
        $ config.skipping = "fast"
        call yan_prologue
        call yan_ch1
        call yan_ch2
        call yan_ch3
        call yan_ch4
        call yan_ch5
        call yan_ch6
        python:
            import sys
            print("YAN OK", flush=True); sys.stdout.flush()
            renpy.quit()
        return

    if os.environ.get("FW_PLAYTEST") == "say_shot":
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        scene bg yan izba
        show mother neutral at yan_center
        show screen _yan_shot("/home/desu/bred/art/raw/yan/say_shot.png")
        mother "Долгая реплика для проверки окна: она должна помещаться целиком, имя не должно наезжать на первую строку, и нижняя строка не должна вылезать за панель."
        python:
            import sys
            print("SHOT DONE", flush=True); sys.stdout.flush()
            renpy.quit()
        return

    if os.environ.get("FW_PLAYTEST") == "rollback":
        ## Проверка отката через остановку времени: сколько строк протокола
        ## дописывается за один проход и что остаётся после отката.
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ _rb_step = 0
        "первая реплика до остановки"
        $ _rb_step += 1
        if _rb_step == 1:
            $ _rb_n0 = len(persistent.machine_log or [])
            call machine_stop("проверка остановки времени")
            $ _rb_n1 = len(persistent.machine_log or [])
            $ _rb_can = renpy.can_rollback()
            $ renpy.rollback(True)
        python:
            import sys
            print("RB step", _rb_step, "log", _rb_n0, "->", _rb_n1, "can_rollback", _rb_can,
                  "hist", len(_history_list), flush=True)
            renpy.rollback(True)
            print("RB after second rollback: log", len(persistent.machine_log or []), flush=True)
            sys.stdout.flush()
            renpy.quit()
        return

    if os.environ.get("FW_PLAYTEST") == "inn_shot":
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        scene bg yan inn
        show taverner neutral at yan_right
        show hostess warm at yan_center
        show screen _yan_shot("/home/desu/bred/art/raw/yan/inn_shot.png")
        hostess "Худой. Ешь."
        python:
            import sys
            print("INN SHOT DONE", flush=True); sys.stdout.flush()
            renpy.quit()
        return

    if os.environ.get("FW_PLAYTEST") == "menutest":
        menu:
            "первый":
                $ _mt = 1
            "второй":
                $ _mt = 2
        python:
            import sys
            print("MENU STMT ->", _mt, flush=True); sys.stdout.flush()
            renpy.quit()
        return

    if os.environ.get("FW_PLAYTEST") in ("all", "all2"):
        $ _preferences.text_cps = 0
        $ _preferences.skip_unseen = True
        $ _preferences.transitions = 0
        $ config.skipping = "fast"

        python:
            import sys
            print("PT: start", flush=True); sys.stdout.flush()

        ## Первая новелла — по сценам, а не через story_fireworks: та заканчивается
        ## экраном титров, который в тесте ждёт нажатия и вешает прогон.
        call fw_prologue
        call fw_chapter_one
        call fw_chapter_two
        call fw_chapter_three
        call fw_chapter_four
        call fw_tunnel_wait
        call fw_tunnel_crossing
        call fw_chapter_six

        python:
            import sys
            print("PT: fireworks ok", flush=True); sys.stdout.flush()

        ## Вторая новелла: маршрут задаём напрямую, чтобы не проходить карточки.
        call tk_prologue
        $ tk_girl = "aya"
        call tk_route_aya
        call tk_ch5
        call tk_ch6

        python:
            import sys
            print("PT: tokens ok ending=%r" % tk_ending, flush=True); sys.stdout.flush()

        ## Третья новелла: меню в пятой главе отвечает заглушка из init-блока.
        call rt_prologue
        $ print("RT: prologue ok", flush=True)
        call rt_ch1
        $ print("RT: ch1 ok", flush=True)
        call rt_ch2
        $ print("RT: ch2 ok", flush=True)
        call rt_ch3
        $ print("RT: ch3 ok", flush=True)
        call rt_ch4
        $ print("RT: ch4 ok", flush=True)
        call rt_ch5

        python:
            import sys
            print("PT: ration ok ending=%r" % rt_ending, flush=True); sys.stdout.flush()

        python:
            print("PLAYTEST OK all endings: fireworks=%r tokens=%r ration=%r"
                  % (persistent.ending_fireworks, persistent.ending_tokens,
                     persistent.ending_ration))
            renpy.quit()
        return

    if os.environ.get("FW_PLAYTEST") == "prefs":
        python:
            preferences.fullscreen = True
            renpy.show_screen("preferences", _layer="screens")
            renpy.pause(0.6, hard=True)
            renpy.screenshot("/tmp/prefs.png")
            renpy.quit()
        return

    if os.environ.get("FW_PLAYTEST") == "stop":
        ## Кадр остановки времени: затемнение должно лежать на сцене, а бокс с
        ## репликой машины — остаться не затемнённым.
        python:
            preferences.fullscreen = True
            renpy.scene()
            renpy.show("bg fw tunnel")
            renpy.show("fw dim")
            renpy.show_screen("machine_pause")
            renpy.show_screen("say", _layer="screens", who="МАШИНА",
                              what="Я знаю, что будет дальше. Ты — нет.")
            renpy.pause(0.6, hard=True)
            renpy.screenshot("/tmp/stop.png")
            renpy.quit()
        return

    if os.environ.get("FW_PLAYTEST") == "input":
        ## Real input interaction, typed into, screenshotted mid-flight, then
        ## answered by the probe screen's timer so the run terminates.
        python:
            preferences.fullscreen = True
            for ch in "name":
                renpy.queue_event("K_" + ch)
        $ _fw_probe_name = renpy.input("Имя:", default="наблюдатель", length=20,
                                       screen="fw_input_probe", pixel_width=880)
        $ print("INPUT VALUE %r" % _fw_probe_name)
        $ renpy.quit()
        return

    if os.environ.get("FW_PLAYTEST") == "talk":
        python:
            for key in ("again", "after_shore", "after_boat", "math", "before_dawn"):
                lines = machine_monologue(key)
                assert lines, key
                print("MONO %-12s %2d lines | %s" % (key, len(lines), lines[0][:60]))
            print("PLAYTEST OK talk")
            renpy.quit()
        return

    $ _preferences.text_cps = 0
    $ _preferences.skip_unseen = True
    $ _preferences.skip_after_choices = True
    $ _preferences.transitions = 0
    $ config.skipping = "fast"

    call machine_stop("проверка: время остановлено")

    call fw_prologue
    call fw_chapter_one
    call fw_chapter_two
    call fw_chapter_three
    call fw_chapter_four

    if os.environ.get("FW_PLAYTEST") == "stay":
        $ fw_ending = "shore"
        call fw_tunnel_wait
    else:
        $ fw_ending = "boat"
        call fw_tunnel_go

    call fw_tunnel_crossing
    call fw_chapter_six

    $ persistent.ending_fireworks = fw_ending

    python:
        print("PLAYTEST OK ending=%r" % fw_ending)
        renpy.quit()

    return
