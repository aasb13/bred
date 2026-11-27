# МАШИНА — The Machine

A small anthology of short visual novels built with Ren'Py, all of it running inside one narrator.

The machine is the frame and the voice: the main menu is its interior, it introduces itself once,
asks your name and remembers it outside the save files, stops time to say one line, and ejects you
back into itself at the end of every story. It never appears in a scene and never explains itself.
Three stories run in its memory — a festival night in a seaside town, an app that promises to
remember, and a freighter carrying nine hundred crates to a mining station.

Russian is the source language and the whole anthology is translated into English; the switch is in
the settings. Text, backgrounds, sprites, CGs and sound effects are AI-made, the music is CC0 /
CC BY from OpenGameArt, and the build makes no network requests at all.

![Меню](docs/screens/menu.png)

## Play

```bash
./run.sh                  # needs Ren'Py 8.6.2 in ~/renpy-sdk, or set RENPY_SDK
./run.sh lint             # the engine's own script check
```

Built archives are attached to the releases page, so nothing has to be installed to play.

## What is inside

| | Novel | Hook |
| --- | --- | --- |
| 1 | **Night of Fireworks** | one night, six chapters, a salute after which half the festival is already dead, and six hours until the evacuation boat |
| 2 | **Warm Circuit** | five names, one model, one plan, and tokens that run out mid-sentence |
| 3 | **Ration** | a freighter, four people, nine hundred crates, and a lane ships are advised not to fly |

Each has two endings; all six end by returning to the machine.

## How it is made

Art comes from a local ComfyUI (Anima-Aesthetic v1.0) — sprites on a chroma plate, keyed to RGBA
with VNCCS, backgrounds and CGs at 1920×1080. One fixed seed per character, two fixed artist tags
for the whole series, one style block, one palette. The full prompt, seed and measurements for every
frame are in [`art/manifest.md`](art/manifest.md) and in the machine-readable generation logs.

Music is normalised to −21 LUFS with an equal-power crossfade folded into the loop point, so a bed
never clicks; the processing script and the measurements are in
[`art/tools/music_prep.py`](art/tools/music_prep.py) and
[`art/audio-credits.md`](art/audio-credits.md).

## Licence

Code is MIT; the novels and their generated art are CC BY-NC-SA 4.0; the music stays with its
authors under CC0 and CC BY. See [LICENSE.md](LICENSE.md).

Русская версия этого файла — [README.md](README.md).
