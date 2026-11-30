## Состояние «Рациона». Главы трогают только rt_sfx/rt_music и две переменные
## финала: rt_power (батарея, проценты) и rt_ending.

default rt_ending = None
default rt_power = 100
default rt_day = 1

default persistent.seen_ration = False
default persistent.ending_ration = None


init python:

    ## Гул привода — не музыка, а сам корпус, поэтому он живёт отдельным каналом:
    ## иначе подложка и гул отбирали бы друг у друга единственный music.
    renpy.music.register_channel("ambient", mixer="music", loop=True, stop_on_mute=True)

    def rt_hum(on=True, fade=4.0, volume=0.55):
        """Гул «Мыши». Тихо, ровно, под всем, что бы ни играло сверху."""
        if on and renpy.loadable("audio/rt/hum.ogg"):
            renpy.music.set_volume(volume, delay=fade, channel="ambient")
            renpy.music.play("audio/rt/hum.ogg", channel="ambient", loop=True,
                             fadein=fade, fadeout=fade, if_changed=True)
        else:
            renpy.music.stop(channel="ambient", fadeout=fade)

    def rt_music(name=None, fade=2.5, volume=0.50):
        """Подложка: audio/rt/<name>.ogg — hull, drift, air."""
        if name is None:
            renpy.music.stop(channel="music", fadeout=fade)
            return
        path = "audio/rt/%s.ogg" % name
        if renpy.loadable(path):
            renpy.music.set_volume(volume, delay=fade, channel="music")
            renpy.music.play(path, channel="music", loop=True,
                             fadein=fade, fadeout=fade, if_changed=True)
        else:
            renpy.music.stop(channel="music", fadeout=fade)

    def rt_sfx(name, volume=0.8):
        """Один выстрел из audio/rt/<name>.ogg. Молчит, если файла нет."""
        path = "audio/rt/%s.ogg" % name
        if renpy.loadable(path):
            renpy.sound.set_volume(volume, channel="sound")
            renpy.sound.play(path, channel="sound")


## Рация с кормовой половиной. Пел называет остаток воздуха вслух, и счётчик
## висит в углу: это единственная цифра, которая в главах 3–5 что-то значит.
##   show screen rt_comms(38)   ->   «Пел · воздух 38 мин»
screen rt_comms(minutes):

    zorder 95

    frame:
        background None
        xalign 0.985
        ypos 34

        vbox:
            spacing 2
            xalign 1.0

            text "рация · корма":
                size 18
                color "#4e5761"
                xalign 1.0

            text "воздух [minutes] мин":
                size 24
                color ("#c85a4a" if minutes <= 15 else "#8e9aa6")
                xalign 1.0
