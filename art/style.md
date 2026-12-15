# Стиль серии — «Ночь фейерверков»

**Решение принято корневым агентом 2026-11-27.** Ни один агент в этом окружении не может смотреть
картинки: все модельные маршруты здесь обслуживает `particle-1`, который отклоняет результаты-изображения.
Поэтому этот файл — решение, принятое по карточкам моделей и проверенным рецептам из `AGENTS.md` §5, а не
по просмотру рендеров. Всё, что идёт ниже по конвейеру, проверяется поэтому **численно** (см.
`scripts/qa.py`), а не эстетически. Стиль заново не обсуждать; менять только по свидетельству, которое
дал человек.

---

## Теги художников — два, а не один

Раньше в `AGENTS.md` §5.8 стояло «один тег художника на всю серию». Для производства, где персонажи и
пейзаж — разные классы ассетов, это неверно, и там это исправлено. В настоящем аниме есть дизайнер
персонажей и художник фонов; в этой серии тоже. Важно, чтобы каждая роль была **закреплена** и никогда
не смешивалась.

| роль | тег | почему |
| --- | --- | --- |
| персонажи (спрайты) | `@kantoku` | мягкие, чистые, выразительные подростки из ТВ-аниме 2010-х; читается как сериальный каст, а не как иллюстрации |
| фоны и CG | `@shinkai makoto` | светящееся небо, приморские городки, кинематографический свет — предмет здесь именно такой |

Третий тег не вводить никогда. Никогда не применять фоновой тег к спрайту и наоборот.

## Дословные строки

Копировать точно. Не пересказывать, не переставлять, не «улучшать».

**STYLE_SPRITE** — префикс каждого промпта спрайта:

```
masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cel shaded anime character, 2010s tv anime character design, @kantoku
```

**STYLE_BG** — префикс каждого промпта фона:

```
masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, muted warm palette, 2010s tv anime background art, @shinkai makoto
```

**STYLE_CG** — префикс каждого промпта CG:

```
masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading, cinematic wide shot, 2010s tv anime key visual, @shinkai makoto
```

**NEG_BG** — негатив для фонов и CG:

```
worst quality, low quality, artist name, blurry, jpeg artifacts, chromatic aberration, text, watermark, signature, border, frame, people in foreground
```

**NEG_SPRITE** — негатив для спрайтов:

```
worst quality, low quality, artist name, blurry, jpeg artifacts, chromatic aberration, 2girls, 2boys, multiple people, crowd, extra limbs, extra arms, cropped head, out of frame, scenery, landscape, gradient background, text, watermark, signature
```

## Скелет спрайта

```
STYLE_SPRITE, 1boy|1girl, solo, cowboy shot, standing, looking at viewer, arms at sides, straight-on front view, centered composition, whole head inside the frame with clear green space above the hair, the top of the head sits in the upper third of the image, nothing is cropped at any edge, plain flat solid green background, simple background, flat even studio lighting, {character description}, {expression tag}
```

- `1boy` / `1girl` и `solo` несут нагрузку: без них Anima охотно рисует двух человек.
- `cowboy shot` — настоящий тег Danbooru, он и даёт кадрирование от середины бедра.
- Раньше фраза о кадрировании звучала как `figure fills the frame from mid-thigh to the top of the head`,
  и на 1024×1536 Anima выполняла её буквально: череп попадал в нулевую строку, и человек, открывший
  файл, видел половину лица. Теперь вместо этого запрошен запас над головой. Замерено на том же сиде и
  промпте с изменением только этой фразы: строки 0–20 давали 14–25 px непрозрачного, стало ноль, а
  череп начинается около строки 40.
- Плашка описана дважды (`plain flat solid green background`, `simple background`), потому что одного
  упоминания не хватает, чтобы в кадр не залез пейзаж.
- `{expression tag}` — один из семи плюс два дополнительных. Ставить последним, чтобы его не размывало.

Теги эмоций, по одному на файл:

| файл | тег |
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

## Плашки и кеинг

`VNCCSChromaKey` определяет цвет плашки по краям изображения, поэтому приглушённый шалфейно-зелёный
рендер кеится так же чисто, как синтетическая хромакей-плашка. Брать цвет, которого на персонаже
**меньше всего**:

| персонаж | одежда | плашка |
| --- | --- | --- |
| `ren` | тёмно-синее юката | **зелёная** |
| `hinata` | коралловое юката | **зелёная** |
| `kaede` | густо-индиговое юката | **зелёная** |
| `daichi` | тёмно-зелёное юката | **синяя** |
| `mio` | бледно-жёлтое юката | **зелёная** |

Фрагмент промпта для синей плашки: `plain flat solid blue background, simple background`.

Граф кеинга: `LoadImage` → `VNCCSChromaKey` (tolerance 0.15, softness 0.12, despill 0.65,
edge_width 3, matte_cleanup 0.1, foreground_recover 0.35, edge_decontaminate 0.75, edge_choke 0.08,
`screen_matte`, `auto`, `straight_rgba`) → `SaveImage`. Использовать `comfy.chroma_key()`.

## Политика сэмплера

| набор | модель | шаги | cfg | сэмплер | канва | замер |
| --- | --- | --- | --- | --- | --- | --- |
| спрайты | Anima + турбо-LoRA | 8 | 1.0 | euler / simple | 1024×1536 | 7.3 с |
| фоны | Anima, без LoRA | 30 | 4.0 | euler / simple | 1920×1080 | 46.1 с |
| CG | Anima, без LoRA | 30 | 4.0 | euler / simple | 1920×1080 | 46.1 с |

Спрайты идут по турбо-рецепту, потому что это единственный набор, которому нужно много вариантов;
фоны и CG — по полному, потому что это изображения, на которые игрок смотрит дольше всего. Никогда не
смешивать режимы внутри набора.

## Сиды

Фиксированы на персонажа, так что проход по эмоциям меняет только выражение. Сид поднимается для
*варианта*, никогда для базы.

| субъект | сид |
| --- | --- |
| `ren` | 110401 |
| `hinata` | 110402 |
| `kaede` | 110403 |
| `daichi` | 110404 |
| `mio` | 110405 |

Фоны используют свои фиксированные сиды, они записываются в `art/manifest.md` по мере изготовления.

## Описания персонажей (дословно, вставлять после скелета)

```
ren:     teenage boy, 17 years old, short messy black hair, grey eyes, lean build, tired watchful face, dark navy yukata with thin white vertical stripes, obi belt
hinata:  teenage girl, 17 years old, warm brown hair in a short high ponytail, amber eyes, athletic shoulders, open friendly face, coral yukata with small sunflower print, obi belt
kaede:   teenage girl, 17 years old, long straight black hair, thin silver-framed glasses, narrow sharp eyes, upright posture, deep indigo yukata with faint asanoha pattern, obi belt
daichi:  teenage boy, 17 years old, short spiky brown hair, broad shoulders, thick eyebrows, wide mouth, dark green yukata with sleeves pushed up, bare forearms, obi belt
mio:     young girl, 10 years old, short black hair with a small white hairpin, large dark eyes, small frame, pale yellow yukata with tiny floral print, obi belt
```

## Правила промптинга, которые кусаются

- Теги строчными буквами, слова через пробел, никогда подчёркивания. Теги `score_*` не попадают ни в
  положительный, ни в отрицательный промпт.
- Взвешивание у Anima слабое: `(chibi:2)`, а не `(chibi:1.2)`.
- Тегам художников нужен префикс `@`, иначе они почти не считываются.
- Предложения обычным языком помогают: добавь фразу о настроении
  (`the light is cold and blue, the street is empty`) — она направляет композицию сильнее, чем теги.
- Не добавлять `score_1`/`score_2`/`score_3` никуда.

---

## Новелла №4 — «Нож» (2026-12-01)

Всё по §5.5 без изменений: **Anima-Aesthetic v1.0 в Q5_K_M** через `UnetLoaderGGUF`, энкодер
`qwen_3_06b_base`, `qwen_image_vae`, турбо-LoRA для спрайтов и полный рецепт для мест. Модель
лежит в `~/ComfyUI-Shared/models/`, а не в самой папке ComfyUI, поэтому `GET /models/diffusion_models`
её не показывает — она видна в `UnetLoaderGGUF` и запускается. Проверять наличие модели нужно
через `/object_info/UnetLoaderGGUF`, а не через `/models`: эндпоинт перечисляет папки инсталляции,
а не пути из `--extra-model-paths-config`.

Замеры на этой машине (RTX 3050 Laptop, 4 ГБ VRAM, через тот же туннель, что и раньше):

| рецепт | канва | время |
| --- | --- | --- |
| BG, 30 шагов, CFG 4.0, `euler`/`simple` | 1920×1080 | **254 с** |
| спрайт, турбо, 8 шагов, CFG 1.0 | 1024×1536 | **33 с** |

Отсюда расписание: спрайты считаются пачкой за пять минут, фоны идут по кадру и занимают
около сорока минут на весь сет. Резать разрешение до 1536×864, чтобы ускорить, не нужно —
качество важнее сорока минут.

**Палитра «Ножа»:** охра, сажа, мокрая зелень, побеленая глина. Ни одного чистого цвета, ни
одного источника электрического света. Дом темнее трактира, трактир теплее дома, лес зеленее
всего и хуже всего освещён.

**Правило, добавленное «Ножом»: у фона нет людей.** Фон — это место, а не кадр. В положительном
промпте стоит `empty room` / `nobody in the frame`, а в негативе перечислены все человеческие
существительные (`people, person, human figure, 1boy, 1girl, man, woman, crowd, silhouette,
nude, naked, skin, body, hands`). При CFG 4.0 негатив работает. Люди — только на CG и на
спрайтах, и только те, кого написал сценарий. Один раз этого правила не хватило: в промпт
ночной горницы попала спящая фигура, и кадр полетел в мусор — отсюда правило и записано.

**Сиды:** Ян 440401, Иржик 440402, мать 440403, разбойник 440404; фоны — 440101–440110, CG —
440111–440114.
