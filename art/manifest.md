# Манифест ассетов — «Ночь фейерверков»

Собран командой `python3 scripts/manifest.py` из тех же таблиц, что читают генераторы.
Руками не править: менять `art/style.md` или генератор, потом пересобрать.

Стилевые строки, два тега художников и политика сэмплера — в `art/style.md`.

Общее для каждой строки, если не сказано иное: Anima-Aesthetic v1.0, энкодер `qwen_3_06b_base`, `qwen_image_vae`, euler/simple.

## Спрайты — 1024×1536 RGBA, турбо, 8 шагов, CFG 1.0

| файл | персонаж | эмоция | сид | плашка | промпт (стилевой блок сокращён) | покрытие | α в норме |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ren neutral.png` | ren | neutral | 110401 | green | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short messy black hair, grey eyes, lean, tired watchful face, dark navy yukata with … | 0.510 | ок |
| `ren happy.png` | ren | happy | 110401 | green | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short messy black hair, grey eyes, lean, tired watchful face, dark navy yukata with … | 0.506 | ок |
| `ren sad.png` | ren | sad | 110401 | green | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short messy black hair, grey eyes, lean, tired watchful face, dark navy yukata with … | 0.503 | ок |
| `ren angry.png` | ren | angry | 110401 | green | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short messy black hair, grey eyes, lean, tired watchful face, dark navy yukata with … | 0.508 | ок |
| `ren surprised.png` | ren | surprised | 110401 | green | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short messy black hair, grey eyes, lean, tired watchful face, dark navy yukata with … | 0.499 | ок |
| `ren shy.png` | ren | shy | 110401 | green | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short messy black hair, grey eyes, lean, tired watchful face, dark navy yukata with … | 0.478 | ок |
| `ren thinking.png` | ren | thinking | 110401 | green | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short messy black hair, grey eyes, lean, tired watchful face, dark navy yukata with … | 0.458 | ок |
| `hinata neutral.png` | hinata | neutral | 110402 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, warm brown hair in a short high ponytail, amber eyes, athletic shoulders, coral yu… | 0.516 | ок |
| `hinata happy.png` | hinata | happy | 110402 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, warm brown hair in a short high ponytail, amber eyes, athletic shoulders, coral yu… | 0.492 | ок |
| `hinata sad.png` | hinata | sad | 110402 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, warm brown hair in a short high ponytail, amber eyes, athletic shoulders, coral yu… | 0.522 | ок |
| `hinata angry.png` | hinata | angry | 110402 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, warm brown hair in a short high ponytail, amber eyes, athletic shoulders, coral yu… | 0.523 | ок |
| `hinata surprised.png` | hinata | surprised | 110402 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, warm brown hair in a short high ponytail, amber eyes, athletic shoulders, coral yu… | 0.494 | ок |
| `hinata shy.png` | hinata | shy | 110402 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, warm brown hair in a short high ponytail, amber eyes, athletic shoulders, coral yu… | 0.493 | ок |
| `hinata thinking.png` | hinata | thinking | 110402 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, warm brown hair in a short high ponytail, amber eyes, athletic shoulders, coral yu… | 0.476 | ок |
| `kaede neutral.png` | kaede | neutral | 110403 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, long straight black hair, thin silver-framed glasses, narrow sharp eyes, upright p… | 0.574 | ок |
| `kaede happy.png` | kaede | happy | 110403 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, long straight black hair, thin silver-framed glasses, narrow sharp eyes, upright p… | 0.559 | ок |
| `kaede sad.png` | kaede | sad | 110403 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, long straight black hair, thin silver-framed glasses, narrow sharp eyes, upright p… | 0.581 | ок |
| `kaede angry.png` | kaede | angry | 110403 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, long straight black hair, thin silver-framed glasses, narrow sharp eyes, upright p… | 0.574 | ок |
| `kaede surprised.png` | kaede | surprised | 110403 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, long straight black hair, thin silver-framed glasses, narrow sharp eyes, upright p… | 0.591 | ок |
| `kaede shy.png` | kaede | shy | 110403 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, long straight black hair, thin silver-framed glasses, narrow sharp eyes, upright p… | 0.557 | ок |
| `kaede thinking.png` | kaede | thinking | 110403 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, long straight black hair, thin silver-framed glasses, narrow sharp eyes, upright p… | 0.541 | ок |
| `daichi neutral.png` | daichi | neutral | 110404 | blue | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short spiky brown hair, broad shoulders, thick eyebrows, wide mouth, dark green yuka… | 0.520 | ок |
| `daichi happy.png` | daichi | happy | 110404 | blue | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short spiky brown hair, broad shoulders, thick eyebrows, wide mouth, dark green yuka… | 0.491 | ок |
| `daichi sad.png` | daichi | sad | 110404 | blue | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short spiky brown hair, broad shoulders, thick eyebrows, wide mouth, dark green yuka… | 0.505 | ок |
| `daichi angry.png` | daichi | angry | 110404 | blue | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short spiky brown hair, broad shoulders, thick eyebrows, wide mouth, dark green yuka… | 0.530 | ок |
| `daichi surprised.png` | daichi | surprised | 110404 | blue | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short spiky brown hair, broad shoulders, thick eyebrows, wide mouth, dark green yuka… | 0.508 | ок |
| `daichi shy.png` | daichi | shy | 110404 | blue | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short spiky brown hair, broad shoulders, thick eyebrows, wide mouth, dark green yuka… | 0.496 | ок |
| `daichi thinking.png` | daichi | thinking | 110404 | blue | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short spiky brown hair, broad shoulders, thick eyebrows, wide mouth, dark green yuka… | 0.503 | ок |
| `mio neutral.png` | mio | neutral | 110405 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, young girl, 10, short black hair with a small white hairpin, large dark eyes, small frame, pale yell… | 0.517 | ок |
| `mio happy.png` | mio | happy | 110405 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, young girl, 10, short black hair with a small white hairpin, large dark eyes, small frame, pale yell… | 0.500 | ок |
| `mio sad.png` | mio | sad | 110405 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, young girl, 10, short black hair with a small white hairpin, large dark eyes, small frame, pale yell… | 0.515 | ок |
| `mio angry.png` | mio | angry | 110405 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, young girl, 10, short black hair with a small white hairpin, large dark eyes, small frame, pale yell… | 0.520 | ок |
| `mio surprised.png` | mio | surprised | 110405 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, young girl, 10, short black hair with a small white hairpin, large dark eyes, small frame, pale yell… | 0.509 | ок |
| `mio shy.png` | mio | shy | 110405 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, young girl, 10, short black hair with a small white hairpin, large dark eyes, small frame, pale yell… | 0.505 | ок |
| `mio thinking.png` | mio | thinking | 110405 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, young girl, 10, short black hair with a small white hairpin, large dark eyes, small frame, pale yell… | 0.522 | ок |
| `hinata pale.png` | hinata | pale | 110402 | green | STYLE_SPRITE, 1girl, solo, cowboy shot, standing, looking at viewer, teenage girl, 17, warm brown hair in a short high ponytail, amber eyes, athletic shoulders, coral yu… | 0.490 | ок |
| `daichi serious.png` | daichi | serious | 110404 | blue | STYLE_SPRITE, 1boy, solo, cowboy shot, standing, looking at viewer, teenage boy, 17, short spiky brown hair, broad shoulders, thick eyebrows, wide mouth, dark green yuka… | 0.532 | ок |

## Фоны — 1920×1080 непрозрачные, полная модель, 30 шагов, CFG 4.0

| файл | сид | промпт (стилевой блок сокращён) | средняя яркость | проверка |
| --- | --- | --- | --- | --- |
| `bg fw festival dusk.png` | 220101 | STYLE_BG, narrow shopping street of a small seaside town, red paper lanterns strung overhead, wooden stalls and shop fronts along both sides, deep sky above the rooftops, straight one-point… | 0.359 | ок |
| `bg fw festival night.png` | 220101 | STYLE_BG, narrow shopping street of a small seaside town, red paper lanterns strung overhead, wooden stalls and shop fronts along both sides, deep sky above the rooftops, straight one-point… | 0.380 | ок |
| `bg fw festival panic.png` | 220101 | STYLE_BG, narrow shopping street of a small seaside town, red paper lanterns strung overhead, wooden stalls and shop fronts along both sides, deep sky above the rooftops, straight one-point… | 0.364 | ок |
| `bg fw fireworks sky.png` | 220102 | STYLE_BG, night sky over the town seen from below the rooftops, several large fireworks, smoke drifting, silhouetted roof tiles and power lines, warm lantern light, red and amber, summer ev… | 0.357 | ок |
| `bg fw konbini lit.png` | 220201 | STYLE_BG, interior of a small Japanese convenience store, shelves of drinks and instant food along both sides, a magazine rack near the front, a glass front door, fluorescent ceiling light … | 0.499 | ок |
| `bg fw konbini dark.png` | 220201 | STYLE_BG, interior of a small Japanese convenience store, shelves of drinks and instant food along both sides, a magazine rack near the front, a glass front door, all the lights off, shelve… | 0.183 | ок |
| `bg fw street dark.png` | 220202 | STYLE_BG, narrow residential street of the town, low houses, concrete block walls, a vending machine glowing alone at the far end, power lines overhead, night, no electric light, deep shado… | 0.202 | ок |
| `bg fw station night.png` | 220203 | STYLE_BG, a small rural train station building, dark windows, a bicycle rack, a rusted sign, overgrown weeds between the sleepers, night, no electric light, deep shadows, cold desaturated b… | 0.173 | ок |
| `bg fw platform night.png` | 220204 | STYLE_BG, the platform of that station, empty tracks, a single dim lamp, the sea barely visible past the far fence, night, no electric light, deep shadows, cold desaturated blue, moonlight … | 0.178 | ок |
| `bg fw school night.png` | 220205 | STYLE_BG, a Japanese school building seen from the front gate, dark windows, a chain-link fence, a single emergency light over the entrance, night, no electric light, deep shadows, cold des… | 0.151 | ок |
| `bg fw school corridor.png` | 220206 | STYLE_BG, the school corridor, long perspective, cold moonlight through the tall windows on the left, polished floor reflecting it, closed classroom doors, night, no electric light, deep sh… | 0.275 | ок |
| `bg fw gym.png` | 220207 | STYLE_BG, the school gymnasium interior, dark wooden floor, folded equipment, one weak emergency light above the stage, high dark ceiling, night, no electric light, deep shadows, cold desat… | 0.145 | ок |
| `bg fw tunnel.png` | 220301 | STYLE_BG, a road tunnel bored through a hillside, concrete portal and concrete walls, a rusty warning sign, the mouth of the tunnel seen from outside, darkness beyond, one working sodium la… | 0.225 | ок |
| `bg fw tunnel deep.png` | 220301 | STYLE_BG, a road tunnel bored through a hillside, concrete portal and concrete walls, a rusty warning sign, deep inside the tunnel, faint red emergency lamps receding into the dark, a pale … | 0.199 | ок |
| `bg fw port dawn.png` | 220401 | STYLE_BG, a small fishing port, a white evacuation boat moored alongside a concrete quay, cranes and nets, pink and gold sky over the water, dawn, low sun, pale pink and gold over calm wate… | 0.735 | ок |
| `bg fw shore dawn.png` | 220402 | STYLE_BG, a concrete breakwater at the edge of the sea, low railing, calm water, the sun just above the horizon, dawn, low sun, pale pink and gold over calm water, long shadows, pale and so… | 0.604 | ок |
| `bg fw title.png` | 220501 | STYLE_BG, the town seen from the harbour, fireworks over the rooftops, red lanterns in the foreground, dark water, warm lantern light, red and amber, summer evening, | 0.347 | ок |

## Рамка — МАШИНА (главное меню и подложка диалога), 1920×1080

| файл | сид | промпт | проверка |
| --- | --- | --- | --- |
| `bg machine hall.png` | 710001 | STYLE_BG, an impossible interior, endless racks of computers and cables receding into darkness, the machinery curving away like the inside of a planet, thousands of tiny blue indi… | ок |
| `bg machine eye.png` | 710002 | STYLE_BG, close view of an immense machine core, concentric rings of dark metal and dense circuitry around a single cold white light, cabling like veins | ок |

## CG — 1920×1080 непрозрачные, полная модель, 30 шагов, CFG 4.0

| файл | сид | промпт (стилевой блок сокращён) | средняя яркость | проверка |
| --- | --- | --- | --- | --- |
| `cg fw fireworks crowd.png` | 415101 | STYLE_CG, five teenagers in yukata seen from behind and the side on the festival street, faces lifted to a huge firework, lantern light on their shoulders, warm lantern light from below, fi… | 0.538 | ок |
| `cg fw bite.png` | 415102 | STYLE_CG, close view in near darkness, a young woman's forearm and shoulder, teeth marks and blood, another hand gripping her sleeve, no faces, almost no light, one hard rim light, the rest… | 0.136 | ок |
| `cg fw tunnel dark.png` | 415103 | STYLE_CG, inside the tunnel with no light at all, a hand flat on the concrete wall, the faintest red glow far ahead, faces hidden, near-total darkness, one faint red glow far ahead | 0.220 | ок |
| `cg fw gym door.png` | 415104 | STYLE_CG, the school gym door from the corridor side, wire-mesh window, several silhouettes behind the glass refusing to open, one eye at the mesh, cold light behind the door, silhouettes, … | 0.184 | ок |
| `cg fw port farewell.png` | 415105 | STYLE_CG, dawn at the port, a white boat pulling away from the quay, a teenage boy standing alone at the edge with his back to the camera, pink water, dawn, low pink sun on water, the figur… | 0.659 | ок |
| `cg fw mio flashlight.png` | 415106 | STYLE_CG, a small girl on the concrete breakwater at sunrise holding a cheap flashlight switched on, its weak beam visible in the morning air, she is looking at it, not at the sea, sunrise,… | 0.498 | ок |

## Аудио

Четыре музыкальные подложки **взяты** (CC0 / CC BY) и обработаны `scripts/music_prep.py`; названия, авторы и лицензии — в `art/audio-credits.md`. Так же обстоит дело с каждым звуковым эффектом.

| файл | где звучит |
| --- | --- |
| `festival.ogg` | Hot Springs Town — Kistol, CC0. Первая глава, до того как фейерверк повернёт |
| `night.ogg` | Oriental Somber — Tozan, CC0. Подложка по умолчанию, город со всем выключенным |
| `tension.ogg` | Ancient caverns — congusbongus, CC0. Тоннель и школа |
| `dawn.ogg` | Kawarayu — Yubatake, CC BY 4.0. Шестая глава, порт |
| `machine_power.ogg` | Claimed by the Void, CC0. Машина показывает свой масштаб |
| `machine_awe.ogg` | Ghosts in the Machine (Ruskerdax), CC0. Трепет, малость |
| `machine_awe_deep.ogg` | Deep Space Array, CC0. То же, холоднее |
| `machine_calm.ogg` | Endless Void, CC0. Меню, присутствие без действия |
| `heart.ogg` | взят. Под укусом в конце первой главы |
| `boom.ogg` | вспышки фейерверка |
| `door.ogg` | дверь спортзала, дверь комбини |
| `step.ogg` | один шаг в тоннеле |
| `buzz.ogg` | люминесцентные лампы и экраны телефонов |

## Новелла №2 — «Тёплый контур»

Отрендерено по турбо-рецепту из `scripts/gen_tk_sprites.py` и `gen_tk_bg.py`; полный промпт,
сид и замер по каждому файлу лежат в `art/raw/tk/generation_log.json`, который и есть
достоверная запись. Таблица ниже — те же данные с отрезанным общим стилевым блоком.

| файл | сид | промпт (стилевой блок сокращён) | статус |
| --- | --- | --- | --- |
| `tk aya guarded.png` | 120401 | soft round face, light brown chin-length hair, warm hazel eyes, oversized cream knit sweater, small silver pendant, lips pressed together, closed mout | ок |
| `tk aya hurt.png` | 120401 | soft round face, light brown chin-length hair, warm hazel eyes, oversized cream knit sweater, small silver pendant, raised inner eyebrows, looking at  | ок |
| `tk aya neutral.png` | 120401 | soft round face, light brown chin-length hair, warm hazel eyes, oversized cream knit sweater, small silver pendant, neutral expression, calm face, clo | ок |
| `tk aya warm.png` | 120401 | soft round face, light brown chin-length hair, warm hazel eyes, oversized cream knit sweater, small silver pendant, soft half smile, gentle smile, eye | ок |
| `tk kana guarded.png` | 120403 | long dark chestnut hair tied low, calm narrow eyes, camel wool coat over a black turtleneck, upright posture, lips pressed together, closed mouth, loo | ок |
| `tk kana hurt.png` | 120404 | long dark chestnut hair tied low, calm narrow eyes, camel wool coat over a black turtleneck, upright posture, raised inner eyebrows, looking at viewer | ок |
| `tk kana neutral.png` | 120403 | long dark chestnut hair tied low, calm narrow eyes, camel wool coat over a black turtleneck, upright posture, neutral expression, calm face, closed mo | ок |
| `tk kana warm.png` | 120403 | long dark chestnut hair tied low, calm narrow eyes, camel wool coat over a black turtleneck, upright posture, soft half smile, gentle smile, eyes slig | ок |
| `tk nao guarded.png` | 120405 | straight black hair to the shoulders with a blunt fringe, pale skin, downturned eyes, long pale blue cardigan, small frame, lips pressed together, clo | ок |
| `tk nao hurt.png` | 120405 | straight black hair to the shoulders with a blunt fringe, pale skin, downturned eyes, long pale blue cardigan, small frame, raised inner eyebrows, loo | ок |
| `tk nao neutral.png` | 120405 | straight black hair to the shoulders with a blunt fringe, pale skin, downturned eyes, long pale blue cardigan, small frame, neutral expression, calm f | ок |
| `tk nao warm.png` | 120405 | straight black hair to the shoulders with a blunt fringe, pale skin, downturned eyes, long pale blue cardigan, small frame, soft half smile, gentle sm | ок |
| `tk rin guarded.png` | 120404 | sharp jaw, short black hair tucked behind one ear, dark eyes, black hoodie under a grey jacket, small silver earring, faint scar on one eyebrow, lips  | ок |
| `tk rin hurt.png` | 120404 | sharp jaw, short black hair tucked behind one ear, dark eyes, black hoodie under a grey jacket, small silver earring, faint scar on one eyebrow, raise | брак |
| `tk rin neutral.png` | 120404 | sharp jaw, short black hair tucked behind one ear, dark eyes, black hoodie under a grey jacket, small silver earring, faint scar on one eyebrow, neutr | ок |
| `tk rin warm.png` | 120402 | sharp jaw, short black hair tucked behind one ear, dark eyes, black hoodie under a grey jacket, small silver earring, faint scar on one eyebrow, soft  | ок |
| `tk yuki guarded.png` | 120404 | short copper hair with a bright clip, wide eyes, oversized navy varsity jacket, headphones around the neck, lips pressed together, closed mouth, looki | ок |
| `tk yuki hurt.png` | 120404 | short copper hair with a bright clip, wide eyes, oversized navy varsity jacket, headphones around the neck, raised inner eyebrows, looking at viewer,  | ок |
| `tk yuki neutral.png` | 120404 | short copper hair with a bright clip, wide eyes, oversized navy varsity jacket, headphones around the neck, neutral expression, calm face, closed mout | ок |
| `tk yuki warm.png` | 120404 | short copper hair with a bright clip, wide eyes, oversized navy varsity jacket, headphones around the neck, soft half smile, gentle smile, eyes slight | ок |

## Новелла №3 — «Рацион»

Два журнала, потому что фоны и спрайты делаются разными скриптами:
`art/raw/rt/generation_log_bg.json` и `art/raw/rt/generation_log_sprites.json`.

| файл | сид | промпт (стилевой блок сокращён) | статус |
| --- | --- | --- | --- |
| `bg rt aft.png` | 420104 | the interior of the torn-off stern half of a cargo ship, a dark compartment with ripped cables hanging from the ceiling, torn bulkheads open to space, | брак |
| `bg rt bridge.png` | 420102 | the cramped cockpit of a small cargo hauler, two worn padded seats, a low console of scratched buttons and toggle switches, a wide viewport looking ou | ок |
| `bg rt bunk.png` | 420105 | a cramped two-person cabin on a cargo ship, two stacked bunk beds with thin mattresses, a thin curtain half drawn, a small night light on the wall, bo | ок |
| `bg rt corridor.png` | 420103 | a narrow corridor inside a small cargo ship, walls barely wide enough for one person, a single yellow lamp on the ceiling, a steel ladder at the far e | ок |
| `bg rt dock.png` | 420101 | a freight dock at dawn on a cold frontier station, cracked concrete apron, long stacks of grey shipping crates, an old flatbed truck parked at the ber | ок |
| `bg rt galley.png` | 420106 | the little mess room of a cargo ship, a narrow table with plates screwed down to it, a two-burner stove, a shelf of mismatched mugs, a bench seat, a k | брак |
| `bg rt hold.png` | 420107 | the cargo hold of a small hauler, tall stacks of grey ration crates lashed with ratchet straps, a narrow aisle between the stacks, the ribs of the hul | ок |
| `bg rt lane.png` | 420108 | the view from the cockpit of a small cargo ship in flight, the dark void ahead, a sparse scattering of faint stars, a distant hazy band of pale glow w | ок |
| `bg rt wreck.png` | 420108 | a small cargo ship broken in two in the void, the bow intact and dark, the stern half burning with a bright orange fire along its torn edge, the fire  | ок |
| `cg rt bunk.png` | 420111 | two people lying close together in a ship's bunk in the half dark, a small warm night light on the wall, their shoulders and arms bare above a thin bl | ок |
| `cg rt halves.png` | 420110 | two halves of a broken cargo ship separated by empty space, fire pouring out of the stern's torn edge and lighting its own hull plates, the bow dark a | ок |
| `cg rt impact.png` | 420109 | the moment a torpedo strikes the hull of a small cargo ship, a blinding flash at the hull, the plating tearing open, metal fragments and debris flying | ок |
| `rt pel guarded.png` | 420402 | short sandy hair combed flat, short stubble, one smudge of engine grease on a cheek, olive flight jacket with a torn pocket, lips pressed together, cl | ок |
| `rt pel hurt.png` | 420402 | short sandy hair combed flat, short stubble, one smudge of engine grease on a cheek, olive flight jacket with a torn pocket, raised inner eyebrows, lo | ок |
| `rt pel neutral.png` | 420402 | short sandy hair combed flat, short stubble, one smudge of engine grease on a cheek, olive flight jacket with a torn pocket, neutral expression, calm  | ок |
| `rt pel warm.png` | 420402 | short sandy hair combed flat, short stubble, one smudge of engine grease on a cheek, olive flight jacket with a torn pocket, soft half smile, gentle s | ок |
| `rt saya guarded.png` | 420401 | short dark hair tied back with a frayed band, sharp grey eyes, a small burn scar on one forearm, grey work overalls over a striped long-sleeve shirt,  | ок |
| `rt saya hurt.png` | 420401 | short dark hair tied back with a frayed band, sharp grey eyes, a small burn scar on one forearm, grey work overalls over a striped long-sleeve shirt,  | ок |
| `rt saya neutral.png` | 420401 | short dark hair tied back with a frayed band, sharp grey eyes, a small burn scar on one forearm, grey work overalls over a striped long-sleeve shirt,  | ок |
| `rt saya warm.png` | 420401 | short dark hair tied back with a frayed band, sharp grey eyes, a small burn scar on one forearm, grey work overalls over a striped long-sleeve shirt,  | ок |
| `rt tess guarded.png` | 420403 | shoulder-length iron-grey hair, calm narrow eyes, deep lines around the mouth, dark blue sweater with a worn courier patch, lips pressed together, clo | ок |
| `rt tess hurt.png` | 420403 | shoulder-length iron-grey hair, calm narrow eyes, deep lines around the mouth, dark blue uniform sweater with a worn courier patch, raised inner eyebr | ок |
| `rt tess neutral.png` | 420403 | shoulder-length iron-grey hair, calm narrow eyes, deep lines around the mouth, dark blue uniform sweater with a worn courier patch, neutral expression | ок |
| `rt tess warm.png` | 420403 | shoulder-length iron-grey hair, calm narrow eyes, deep lines around the mouth, dark blue uniform sweater with a worn courier patch, soft half smile, g | ок |

Четыре кадра Пела — единственные спрайты в серии, отрендеренные не турбо: граф на восемь шагов
сэмплит при CFG 1.0, где отрицательная ветка не считается вовсе, и на его волосах постоянно
оказывались мелкие фигуры и обломки. Он идёт по полному рецепту, 30 шагов при CFG 4, по 46 с на
кадр, и это единственное место, где правило постоянства из §5.8 нарушено намеренно.


---

# Манифест ассетов — «Нож» (новелла №4)

Написан руками, а не `manifest.py`: тот генератор привязан к таблицам новеллы №1. Строки выведены из `art/raw/yan/generation_log_*.json`, которые генераторы пишут по ходу работы, так что сид и промпт здесь ровно те, с которыми кадр рендерился.

Общее для каждой строки: **Anima-Aesthetic v1.0 Q5_K_M** (`UnetLoaderGGUF`), энкодер `qwen_3_06b_base`, `qwen_image_vae`, euler/simple.


## Фоны и CG — рендер 1280×720, Lanczos до 1920×1080

| файл | сид | шаги/cfg | рендер | промпт (стилевой блок сокращён) |
| --- | --- | --- | --- | --- |
| `bg yan gate.png` | 440114 | 30 / 4.0 | 135 s | сторожевой пост у моста через речку: плетень из заострённых кольев, ворота, будка под соломой, шест с фонарём, за мостом деревня и стена замка. Людей в кадре нет |
| `bg yan shop.png` | 440113 | 30 / 4.0 | 93 s | a cloth merchant's shop: shelves of wool and linen bolts, a brass balance and iron weights, an open ledger and quill, a dark doorway to the back room. Empty of people |
| `bg yan square.png` | 440112 | 30 / 4.0 | 99 s | a medieval market square in summer: worn cobbles, stalls under patched awnings, onions and dried fish hanging, a low stone well, gabled houses, castle wall and two towers above the roofs. Empty of people |
| `bg yan camp night.png` | 440106 | 30 / 4.0 | 114 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `bg yan camp.png` | 440105 | 30 / 4.0 | 97 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `bg yan inn.png` | 440109 | 30 / 4.0 | 99 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `bg yan izba night.png` | 440102 | 30 / 4.0 | 119 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `bg yan izba.png` | 440101 | 30 / 4.0 | 301 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `bg yan loft.png` | 440110 | 30 / 4.0 | 115 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `bg yan road.png` | 440104 | 30 / 4.0 | 111 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `bg yan tavern.png` | 440103 | 30 / 4.0 | 101 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `bg yan thicket.png` | 440107 | 30 / 4.0 | 105 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `bg yan village.png` | 440108 | 30 / 4.0 | 111 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `cg yan bread.png` | 440114 | 30 / 4.0 | 93 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `cg yan camp.png` | 440112 | 30 / 4.0 | 95 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |
| `cg yan ijik.png` | 440113 | 30 / 4.0 | 93 s, потом 120 s | STYLE_BG, a close shot inside a dark tent at night, a young man asleep on his side with his knees drawn up: broad shoulders, shaggy brown hair, a thin pale scar through one eyebrow, stubble, a brown leather vest over a grey shirt, his face peaceful and turned towards the light; over him, kneeling and seen from behind so his own face is not visible, a second young man holding a short dagger near the sleeper's throat … *(второй прогон: в первом спящий был не похож на Иржика)* |
| `cg yan knife.png` | 440111 | 30 / 4.0 | 97 s | masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai mako… |

## Спрайты — рендер 768×1152, кеинг, Lanczos до 1024×1536 RGBA

| файл | персонаж | эмоция | сид | шаги/cfg | рендер | промпт (стилевой блок сокращён) |
| --- | --- | --- | --- | --- | --- | --- |
| `bandit angry.png` | bandit | angry | 440404 | turbo 8 / 1.0 | 24 s | 1boy, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded a… |
| `bandit neutral.png` | bandit | neutral | 440404 | turbo 8 / 1.0 | 213 s | 1boy, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded a… |
| `bandit2 neutral.png` | bandit2 | neutral | 440405 | turbo 8 / 1.0 | 26 s | 1boy, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded a… |
| `hostess neutral.png` | hostess | neutral | 440407 | turbo 8 / 1.0 | 24 s | 1girl, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded … |
| `hostess warm.png` | hostess | warm | 440407 | turbo 8 / 1.0 | 24 s | 1girl, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded … |
| `ijik angry.png` | ijik | angry | 440402 | turbo 8 / 1.0 | 211 s | 1boy, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded a… |
| `ijik grin.png` | ijik | grin | 440402 | turbo 8 / 1.0 | 33 s | 1boy, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded a… |
| `ijik neutral.png` | ijik | neutral | 440402 | turbo 8 / 1.0 | 337 s | 1boy, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded a… |
| `mother angry.png` | mother | angry | 440403 | turbo 8 / 1.0 | 215 s | 1girl, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded … |
| `mother neutral.png` | mother | neutral | 440403 | turbo 8 / 1.0 | 211 s | 1girl, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded … |
| `neighbour neutral.png` | neighbour | neutral | 440408 | turbo 8 / 1.0 | 24 s | 1girl, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded … |
| `guard neutral.png` | 440425 | 30 / 4.5 er_sde | стражник: шлем с широкими полями на затылке, стёганый льняной подлатник, копьё в руке |
| `guard bored.png` | 440425 | 30 / 4.5 er_sde | тот же стражник, скучающее лицо, полуприкрытые глаза, смотрит мимо |
| `keeper cold.png` | 440409 | 30 / 4.5 er_sde | хозяин деревенского трактира, холодное лицо |
| `mother sad.png` | 440420 | 30 / 4.5 er_sde | мать, печальное лицо, опущенные глаза |
| `mother cold.png` | 440420 | 30 / 4.5 er_sde | мать, холодное лицо, сжатые губы |
| `ijik cold.png` | 440421 | 30 / 4.5 er_sde | Иржик, холодное лицо, прищур |
| `hostess tired.png` | 440422 | 30 / 4.5 er_sde | хозяйка, усталое лицо, тяжёлые веки |
| `neighbour curious.png` | 440423 | 30 / 4.5 er_sde | соседка, любопытный прищур, голова чуть набок |
| `bandit2 grin.png` | 440424 | 30 / 4.5 er_sde | Вацлав, широкая издевательская ухмылка |
| `taverner warm.png` | 440413 | 30 / 4.5 er_sde | трактирщик у замка, мягкая полуулыбка |
| `shopman angry.png` | 440411 | 30 / 4.5 er_sde | лавочник, злое лицо, сведённые брови |
| `boy scared.png` | 440412 | 30 / 4.5 er_sde | мальчик, испуганное лицо, широко открытые глаза |
| `taverner neutral.png` | taverner | neutral | 440406 | turbo 8 / 1.0 | 24 s | 1boy, solo, masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded a… |

Четыре кадра Яна (`yan neutral`, `warm`, `cold`, `fear`) были отрендерены и не пошли в игру: рассказчик в этой серии спрайта не получает. Плашки лежат в `art/raw/yan/dropped/`.

| `shopman neutral.png` | 440411 | 30 / 4.5 er_sde | лавочник лет пятидесяти, седая бородка, чистый передник, испачканные чернилами пальцы, линейка в руке |
| `boy neutral.png` | 440412 | 30 / 4.5 er_sde | мальчик лет десяти, веснушки, передник на вырост, босые ноги, чернильное пятно на руке |
