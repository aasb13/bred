# Asset spec — «Ночь фейерверков»

Single source of truth for every asset this novel needs. Filenames are final: Ren'Py derives
image names by splitting on spaces (`game/images/fw/bg fw port dawn.png` → `bg fw port dawn`),
so **do not rename anything** — the script references these exact names.

Style strings (artist tag, style block, negative prompt) live in `art/style.md`, written by the
style warden. Every prompt is `STYLE_BG`/`STYLE_SPRITE` + the subject line below.

---

## Series look

One night in a small seaside town, summer festival, then a long dark walk to the port at dawn.
Palette: warm lantern red and amber at the festival, cold desaturated blue-black everywhere
after, then pale pink and gold at dawn. Never bright, never cheerful, even in chapter one.

## Characters

All five are in **yukata** the whole night — the story covers a single evening, so the outfits
never change. Cowboy framing (mid-thigh up), facing the viewer, standing.

| tag | name | look |
| --- | --- | --- |
| `ren` | Рен Кисараги, 17 | messy black hair, grey eyes, lean, tired watchful face; dark navy yukata, thin white vertical stripes |
| `hinata` | Хината, 17 | warm brown hair in a short high ponytail, amber eyes, athletic shoulders, open friendly face; coral yukata with small sunflower print |
| `kaede` | Каэдэ Мидзуки, 17 | long straight black hair, thin silver-framed glasses, narrow sharp eyes, upright posture; deep indigo yukata, faint asanoha pattern |
| `daichi` | Дайти, 17 | short spiky brown hair, broad shoulders, thick eyebrows, wide mouth; dark green yukata, sleeves pushed up, bare forearms |
| `mio` | Мио, 10 | short black hair with a small white hairpin, large dark eyes, small frame; pale yellow yukata with a tiny floral print |

Emotions (the fixed set): `neutral happy sad angry surprised shy thinking`.

## Backgrounds — `game/images/fw/`, 1920×1080, opaque

| file | subject |
| --- | --- |
| `bg fw festival dusk.png` | narrow shopping street of a small seaside town at summer dusk, red paper lanterns strung overhead, wooden stalls, warm shop light on wet stone, a few distant festival-goers, deep blue sky above the rooftops |
| `bg fw festival night.png` | the same street and same camera at full night, lanterns lit, dense crowd as soft silhouettes, fireworks blooming above the rooftops |
| `bg fw fireworks sky.png` | the night sky over the town seen from below the rooftops, several large fireworks, smoke drifting, silhouetted roof tiles and power lines |
| `bg fw festival panic.png` | the same street after the crowd breaks, overturned stalls, scattered sandals and a dropped paper fan, spilled food, smoke and drifting lanterns, no people, one fallen lantern burning on the stones |
| `bg fw konbini lit.png` | interior of a small Japanese convenience store at night, fluorescent ceiling light, shelves of drinks and instant food, magazine rack, glass front door showing darkness outside |
| `bg fw konbini dark.png` | the same interior with the lights off, shelves as dark shapes, a thin bar of street light through the glass door, faint reflections |
| `bg fw street dark.png` | narrow residential street of the town at night with every light off, low houses, concrete block walls, a vending machine glowing alone at the far end, power lines overhead |
| `bg fw station night.png` | a small rural train station building at night, dark windows, a bicycle rack, a rusted sign, overgrown weeds between the sleepers |
| `bg fw platform night.png` | the platform of that station at night, empty tracks, a single dim lamp, the sea barely visible past the far fence |
| `bg fw school night.png` | a Japanese school building at night seen from the front gate, dark windows, a chain-link fence, a single emergency light over the entrance |
| `bg fw school corridor.png` | the school corridor at night, long perspective, cold moonlight through the tall windows on the left, polished floor reflecting it, closed classroom doors |
| `bg fw gym.png` | the school gymnasium interior at night, dark wooden floor, folded equipment, one weak emergency light above the stage, high dark ceiling |
| `bg fw tunnel.png` | the mouth of a road tunnel in a hillside at night, concrete portal, a warning sign, darkness beyond, one working sodium lamp inside |
| `bg fw tunnel deep.png` | deep inside the road tunnel, concrete walls, faint red emergency lamps receding into the dark, a pale distant light at the far end |
| `bg fw port dawn.png` | a small fishing port at dawn, a white evacuation boat moored alongside a concrete quay, cranes and nets, pink and gold sky over the water |
| `bg fw shore dawn.png` | a concrete breakwater at the edge of the sea at sunrise, low railing, calm water, the sun just above the horizon, empty |
| `bg fw title.png` | key art: the town seen from the harbour at night, fireworks over the rooftops, red lanterns in the foreground, dark water |

Pairs that must share camera and seed: `festival dusk` / `festival night` / `festival panic`;
`konbini lit` / `konbini dark`.

## Sprites — `game/images/fw/`, 1024×1536, transparent RGBA

`<tag> <emotion>.png`, five characters × seven emotions, plus two extras:

- `hinata pale.png` — grey-faced, exhausted, slightly unfocused (her condition showing)
- `daichi serious.png` — no grin, jaw set, bracing against something

37 files total. Generated on a flat colour plate, then keyed to straight RGBA.

## CGs — `game/images/fw/`, 1920×1080, opaque

| file | subject |
| --- | --- |
| `cg fw fireworks crowd.png` | five teenagers in yukata seen from behind and the side on the festival street, faces lifted to a huge firework, lantern light on their shoulders |
| `cg fw bite.png` | close view in near darkness, a young woman's forearm and shoulder, teeth marks and blood, another hand gripping her sleeve, no faces |
| `cg fw tunnel dark.png` | inside the tunnel with no light at all, a hand flat on the concrete wall, the faintest red glow far ahead, faces hidden |
| `cg fw gym door.png` | the school gym door from the corridor side, wire-mesh window, several silhouettes behind the glass refusing to open, one eye at the mesh |
| `cg fw port farewell.png` | dawn at the port, a white boat pulling away from the quay, a teenage boy standing alone at the edge with his back to the camera, pink water |
| `cg fw mio flashlight.png` | a small girl on the concrete breakwater at sunrise holding a cheap flashlight switched on, its weak beam visible in the morning air, she is looking at it, not at the sea |

## Audio — `game/audio/fw/`

Procedural, generated locally with numpy + ffmpeg (no model exists for this). OGG Vorbis, loopable,
quiet. Ambient beds only — nothing melodic, nothing that draws attention to itself.
