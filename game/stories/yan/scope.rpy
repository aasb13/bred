## Состояние «Ножа». Главы трогают только yan_sfx/yan_music и одну переменную
## прогресса: новелла дописана до площади и первой мысли о деле; дальше
## ещё не написано.

default yan_part = 0
default yan_choice = None
default yan_ijik = None

default persistent.seen_yan = False
default persistent.ending_yan = None


init python:

    def yan_music(name=None, fade=2.5, volume=0.50):
        """Подложка: audio/yan/<name>.ogg — hearth, road, camp, rain, still."""
        if name is None:
            renpy.music.stop(channel="music", fadeout=fade)
            return
        path = "audio/yan/%s.ogg" % name
        if renpy.loadable(path):
            renpy.music.set_volume(volume, delay=fade, channel="music")
            renpy.music.play(path, channel="music", loop=True,
                             fadein=fade, fadeout=fade, if_changed=True)
        else:
            renpy.music.stop(channel="music", fadeout=fade)

    def yan_sfx(name, volume=0.8):
        """Один звук из audio/yan/<name>.ogg. Молчит, если файла нет."""
        path = "audio/yan/%s.ogg" % name
        if renpy.loadable(path):
            renpy.sound.set_volume(volume, channel="sound")
            renpy.sound.play(path, channel="sound")
