# Series style — «Ночь фейерверков»

**Decided by the root agent, 2026-11-27.** No agent in this environment can view images: every
model route here is served by `particle-1`, which refuses image tool results. So this file is a
decision made from the model cards and the verified recipes in `AGENTS.md` §5, not from looking at
renders. Everything downstream must therefore be checked **numerically** (see `art/tools/qa.py`),
not aesthetically. Do not re-litigate the style; change it only with evidence a human produced.

---

## Artist tags — two, not one

`AGENTS.md` §5.8 used to say "one artist tag for the whole series". That is wrong for a production
where characters and scenery are different asset classes, and it is amended there. Real anime has a
character designer and a background artist; so does this series. What matters is that each role is
**fixed** and never mixed.

| role | tag | why |
| --- | --- | --- |
| characters (sprites) | `@kantoku` | soft, clean, expressive 2010s TV-anime teenagers; reads as a series cast, not as illustrations |
| backgrounds and CGs | `@shinkai makoto` | luminous skies, seaside towns, cinematic light — the subject matter is exactly this |

Never introduce a third tag. Never use the background tag on a sprite or the reverse.

## Verbatim strings

Copy these exactly. Do not paraphrase, reorder, or "improve" them.

**STYLE_SPRITE** — prefix of every sprite prompt:

```
masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded anime character, 2010s tv anime character design, @kantoku
```

**STYLE_BG** — prefix of every background prompt:

```
masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai makoto
```

**STYLE_CG** — prefix of every CG prompt:

```
masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cinematic wide shot, 2010s tv anime key visual, @shinkai makoto
```

**NEG_BG** — negative for backgrounds and CGs:

```
worst quality, low quality, artist name, blurry, jpeg artifacts, chromatic aberration, text, watermark, signature, border, frame, people in foreground
```

**NEG_SPRITE** — negative for sprites:

```
worst quality, low quality, artist name, blurry, jpeg artifacts, chromatic aberration, 2girls, 2boys, multiple people, crowd, extra limbs, extra arms, cropped head, out of frame, scenery, landscape, gradient background, text, watermark, signature
```

## Sprite skeleton

```
STYLE_SPRITE, 1boy|1girl, solo, cowboy shot, standing, looking at viewer, arms at sides, straight-on front view, centered composition, whole head inside the frame with clear green space above the hair, the top of the head sits in the upper third of the image, nothing is cropped at any edge, plain flat solid green background, simple background, flat even studio lighting, {character description}, {expression tag}
```

- `1boy` / `1girl` and `solo` are load-bearing: without them Anima happily draws two people.
- `cowboy shot` is a real Danbooru tag and is what produces mid-thigh-up framing.
- The framing clause used to read `figure fills the frame from mid-thigh to the top of the head`
  and at 1024×1536 Anima obeyed it literally: the cranium landed on row 0 and a person looking
  at the file saw half a face. It now asks for headroom instead. Measured on the same seed and
  prompt with only that clause changed: rows 0–20 went from 14–25 px of opaque to none, and the
  skull starts around row 40.
- The plate is described twice (`plain flat solid green background`, `simple background`) because one
  is not enough to keep scenery out.
- `{expression tag}` is one of the seven, plus the two extras. Put it last so it is not diluted.

Expression tags, one per file:

| file | tag |
| --- | --- |
| `neutral` | `neutral expression, calm face, closed mouth` |
| `happy` | `happy, smile, open mouth, cheerful` |
| `sad` | `sad, frown, downcast eyes, hurt expression` |
| `angry` | `angry, furrowed brow, gritted teeth, glaring` |
| `surprised` | `surprised, wide eyes, open mouth, raised eyebrows` |
| `shy` | `blushing, embarrassed, looking away, shy smile` |
| `thinking` | `thinking, hand on chin, looking up, serious expression` |
| `hinata pale` | `pale skin, sickly, exhausted, half-lidded eyes, sweat, blank stare` |
| `daichi serious` | `serious expression, closed mouth, determined, jaw set, no smile` |

## Plates and keying

`VNCCSChromaKey` detects the plate colour from the image borders, so a muted sage-green render keys
as cleanly as a synthetic chroma plate. Use the colour the character wears **least**:

| character | clothing | plate |
| --- | --- | --- |
| `ren` | dark navy yukata | **green** |
| `hinata` | coral yukata | **green** |
| `kaede` | deep indigo yukata | **green** |
| `daichi` | dark green yukata | **blue** |
| `mio` | pale yellow yukata | **green** |

Blue plate prompt fragment: `plain flat solid blue background, simple background`.

Keying graph: `LoadImage` → `VNCCSChromaKey` (tolerance 0.15, softness 0.12, despill 0.65,
edge_width 3, matte_cleanup 0.1, foreground_recover 0.35, edge_decontaminate 0.75, edge_choke 0.08,
`screen_matte`, `auto`, `straight_rgba`) → `SaveImage`. Use `comfy.chroma_key()`.

## Sampler policy

| set | model | steps | cfg | sampler | canvas | measured |
| --- | --- | --- | --- | --- | --- | --- |
| sprites | Anima + turbo LoRA | 8 | 1.0 | euler / simple | 1024×1536 | 7.3 s |
| backgrounds | Anima, no LoRA | 30 | 4.0 | euler / simple | 1920×1080 | 46.1 s |
| CGs | Anima, no LoRA | 30 | 4.0 | euler / simple | 1920×1080 | 46.1 s |

Sprites use the turbo build because they are the one set that needs many variants; backgrounds and
CGs use the full model because they are the images the player looks at longest. Never mix modes
inside a set.

## Seeds

Fixed per character, so an emotion pass changes only the expression. Bump the seed for a *variant*,
never for the base.

| subject | seed |
| --- | --- |
| `ren` | 110401 |
| `hinata` | 110402 |
| `kaede` | 110403 |
| `daichi` | 110404 |
| `mio` | 110405 |

Backgrounds use their own fixed seeds, recorded in `art/manifest.md` as they are made.

## Character descriptions (verbatim, paste after the skeleton)

```
ren:     teenage boy, 17 years old, short messy black hair, grey eyes, lean build, tired watchful face, dark navy yukata with thin white vertical stripes, obi belt
hinata:  teenage girl, 17 years old, warm brown hair in a short high ponytail, amber eyes, athletic shoulders, open friendly face, coral yukata with small sunflower print, obi belt
kaede:   teenage girl, 17 years old, long straight black hair, thin silver-framed glasses, narrow sharp eyes, upright posture, deep indigo yukata with faint asanoha pattern, obi belt
daichi:  teenage boy, 17 years old, short spiky brown hair, broad shoulders, thick eyebrows, wide mouth, dark green yukata with sleeves pushed up, bare forearms, obi belt
mio:     young girl, 10 years old, short black hair with a small white hairpin, large dark eyes, small frame, pale yellow yukata with tiny floral print, obi belt
```

## Prompting rules that bite

- Lowercase tags with spaces, never underscores. `score_*` tags stay out of both prompts.
- Weighting is weak by Anima's standards: `(chibi:2)`, not `(chibi:1.2)`.
- Artist tags need the `@` prefix or they barely register.
- Natural-language sentences help: append one clause describing the mood
  (`the light is cold and blue, the street is empty`) — it steers composition more than tags do.
- Do not add `score_1`/`score_2`/`score_3` anywhere.
