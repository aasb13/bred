## Состояние «Тёплого контура» и всё, что маршрутам нужно от механики.
##
## Маршруты трогают только три вещи: `$ tk_spend(n)` на эмоциональном ударе,
## `$ tk_music("downpour")` для подложки и `$ save_name = "…"` в начале главы.

default tk_girl = None
default tk_ending = None
default tk_tokens = 20000
default tk_wallet = 37

default persistent.seen_tokens = False
default persistent.ending_tokens = None


## Карта «тег → базовое имя образа». Главы 5 и 6 не знают, кого выбрал игрок,
## поэтому берут образ отсюда: show expression (TK_GIRL_IMAGES[tk_girl] + " hurt").
define TK_GIRL_IMAGES = {
    "aya": "tk aya",
    "rin": "tk rin",
    "kana": "tk kana",
    "yuki": "tk yuki",
    "nao": "tk nao",
}


init python:

    def tk_spend(n):
        """Списать токены и перерисовать счётчик. Меньше нуля не уходит."""
        store.tk_tokens = max(0, store.tk_tokens - n)
        if renpy.loadable("audio/tk/tokens.ogg"):
            renpy.sound.set_volume(0.35, channel="sound")
            renpy.sound.play("audio/tk/tokens.ogg", channel="sound")
        renpy.restart_interaction()

    def tk_left_text():
        """Число с неразрывными пробелами: 4 812."""
        return "{:,}".format(store.tk_tokens).replace(",", " ")

    def tk_music(name=None, fade=2.0, volume=0.50):
        """Подложка новеллы: audio/tk/<name>.ogg, тихо, с кроссфейдом."""
        if name is None:
            renpy.music.stop(channel="music", fadeout=fade)
            return
        path = "audio/tk/%s.ogg" % name
        if renpy.loadable(path):
            renpy.music.set_volume(volume, delay=fade, channel="music")
            renpy.music.play(path, channel="music", loop=True,
                             fadein=fade, fadeout=fade, if_changed=True)
        else:
            renpy.music.stop(channel="music", fadeout=fade)


## Счётчик в углу. Это и есть рассказчик: холодная строка поверх сцены,
## которая считает, сколько стоит разговор.
screen tk_meter():

    zorder 90

    frame:
        background None
        xalign 0.985
        ypos 34

        vbox:
            spacing 2
            xalign 1.0

            text "осталось [tk_tokens!q] токенов":
                size 22
                color "#6f7d89"
                xalign 1.0

            text "tk-1 · пробный тариф":
                size 16
                color "#4e5761"
                xalign 1.0
