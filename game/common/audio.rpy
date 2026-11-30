## Audio helpers.
##
## The music beds in game/audio/fw/ are sourced CC0/CC BY tracks, prepared by
## art/tools/music_prep.py and credited in art/audio-credits.md; the effects are
## synthesised by art/tools/audio_gen.py. Nothing here downloads anything, and
## every call is guarded by renpy.loadable, so the novel still plays correctly if
## a track is missing — the game simply goes quiet.
##
## Beds are prepared to -21 LUFS and played at half level, which lands a bed a
## few dB under dialogue. That 0.50 is the same in all three novels; anything
## quieter disappears under the narration on laptop speakers.

init python:

    def fw_music(name=None, fade=2.0, volume=0.50):
        """Cross-fade the music channel to audio/fw/<name>.ogg, or stop it."""

        if name is None:
            renpy.music.stop(channel="music", fadeout=fade)
            return

        path = "audio/fw/%s.ogg" % name
        if renpy.loadable(path):
            renpy.music.set_volume(volume, delay=fade, channel="music")
            renpy.music.play(path, channel="music", loop=True,
                             fadein=fade, fadeout=fade, if_changed=True)
        else:
            renpy.music.stop(channel="music", fadeout=fade)

    def fw_sfx(name, volume=0.8, loop=False):
        """One-shot effect from audio/fw/<name>.ogg. Silent if absent."""

        path = "audio/fw/%s.ogg" % name
        if renpy.loadable(path):
            renpy.sound.set_volume(volume, channel="sound")
            renpy.sound.play(path, channel="sound", loop=loop)
