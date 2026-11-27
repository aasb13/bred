## Клики под неанглийской раскладкой.
##
## Ren'Py запоминает модификаторы последнего клавиатурного события и подставляет
## их во все следующие, включая мышиные (renpy/display/core.py:
## `if ev.type in (KEYDOWN, KEYUP): self.mod = ev.mod` и следом `ev.mod = self.mod`).
## Сам клик описан в keymap как `mouseup_1`, а он компилируется в
## `MOUSEBUTTONUP and not (ev.mod & KMOD_ALT) and not (ev.mod & KMOD_CTRL)`
## (renpy/display/behavior.py, compile_event). Пока в моде висит Alt или Ctrl,
## ни одна кнопка не нажимается и реплика не проматывается кликом — со стороны
## это выглядит как «мышь работает только на английской раскладке».
##
## `anymod_mouseup_1` — тот же левый клик, но без проверки модификаторов. В игре
## нет ни одного действия на Ctrl+клик или Alt+клик, так что терять нечего.

init -10 python:

    for _fw_binding in ("button_select", "dismiss", "bar_deactivate",
                        "drag_deactivate", "viewport_drag_end"):
        _fw_keys = list(config.keymap.get(_fw_binding, ()))
        if "anymod_mouseup_1" not in _fw_keys:
            config.keymap[_fw_binding] = _fw_keys + ["anymod_mouseup_1"]

    del _fw_binding, _fw_keys
