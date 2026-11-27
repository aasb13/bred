# Licence

This repository mixes two kinds of work, so it carries two licences.

## Code — MIT

Everything that makes the build run: `game/**/*.rpy`, `art/tools/**`, `run.sh`, the CI workflow.
Do what you like with it, keep the copyright notice.

```
MIT License

Copyright (c) 2026 the authors of МАШИНА

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## The novels themselves — CC BY-NC-SA 4.0

The writing, the generated images, the characters and the sound effects: everything under
`game/stories/`, `game/images/` and the effect files in `game/audio/`. You may share and adapt
them for non-commercial purposes, with attribution, under the same licence.

The machine's voice, the three stories and their text are the point of this project; the licence
says you can build on them, just not sell them.

## Music — not ours to license

The music beds are third-party tracks from OpenGameArt, CC0 or CC BY 4.0, credited with their
authors and links in [`art/audio-credits.md`](art/audio-credits.md) and in the game's credits
screen. CC BY tracks require the credit to travel with them; the credits screen is how it does.

## Third-party components

- **Ren'Py 8.6.2** — MIT.
- **Noto Sans / Noto Serif** — SIL Open Font License 1.1, bundled in `game/fonts/`.
- **Anima-Aesthetic v1.0** — the model is licensed for non-commercial use; its *outputs* may be
  used commercially. Every generated frame is committed as a plain PNG, so nobody needs the model
  to play or to fork the build.
