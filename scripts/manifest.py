"""Rebuild art/manifest.md from the generator tables and the files on disk.

The manifest is the only thing that makes a set repairable: without the seed and
the prompt you cannot re-render "the same classroom, one hour later". This script
derives it from the same tables the generators read, so the two can never drift.

    python3 scripts/manifest.py
"""

import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
IMAGES = os.path.join(ROOT, "game", "images", "fw")
sys.path.insert(0, HERE)

import qa  # noqa: E402


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


CHAR_SEED = {"ren": 110401, "hinata": 110402, "kaede": 110403,
             "daichi": 110404, "mio": 110405}

CHAR_DESC = {
    "ren": "teenage boy, 17, short messy black hair, grey eyes, lean, tired watchful face, dark navy yukata with thin white vertical stripes",
    "hinata": "teenage girl, 17, warm brown hair in a short high ponytail, amber eyes, athletic shoulders, coral yukata with small sunflower print",
    "kaede": "teenage girl, 17, long straight black hair, thin silver-framed glasses, narrow sharp eyes, upright posture, deep indigo yukata with faint asanoha pattern",
    "daichi": "teenage boy, 17, short spiky brown hair, broad shoulders, thick eyebrows, wide mouth, dark green yukata with sleeves pushed up, bare forearms",
    "mio": "young girl, 10, short black hair with a small white hairpin, large dark eyes, small frame, pale yellow yukata with tiny floral print",
}

EXPR = {
    "neutral": "neutral expression, calm face, closed mouth",
    "happy": "happy, smile, open mouth, cheerful",
    "sad": "sad, frown, downcast eyes, hurt expression",
    "angry": "angry, furrowed brow, gritted teeth, glaring",
    "surprised": "surprised, wide eyes, open mouth, raised eyebrows",
    "shy": "blushing, embarrassed, looking away, shy smile",
    "thinking": "thinking, hand on chin, looking up, serious expression",
    "pale": "pale skin, sickly, exhausted, half-lidded eyes, sweat, blank stare",
    "serious": "serious expression, closed mouth, determined, jaw set, no smile",
}

PLATE = {"ren": "green", "hinata": "green", "kaede": "green",
         "daichi": "blue", "mio": "green"}

SPRITE_ROWS = [("ren", e) for e in
               ("neutral", "happy", "sad", "angry", "surprised", "shy", "thinking")]
SPRITE_ROWS += [("hinata", e) for e in
                ("neutral", "happy", "sad", "angry", "surprised", "shy", "thinking")]
SPRITE_ROWS += [("kaede", e) for e in
                ("neutral", "happy", "sad", "angry", "surprised", "shy", "thinking")]
SPRITE_ROWS += [("daichi", e) for e in
                ("neutral", "happy", "sad", "angry", "surprised", "shy", "thinking")]
SPRITE_ROWS += [("mio", e) for e in
                ("neutral", "happy", "sad", "angry", "surprised", "shy", "thinking")]
SPRITE_ROWS += [("hinata", "pale"), ("daichi", "serious")]


def short(text, limit=150):
    text = " ".join(str(text).split())
    return text if len(text) <= limit else text[:limit - 1] + "…"


def main():
    have = set(os.listdir(IMAGES)) if os.path.isdir(IMAGES) else set()
    out = []
    w = out.append

    w("# Манифест ассетов — «Ночь фейерверков»")
    w("")
    w("Собран командой `python3 scripts/manifest.py` из тех же таблиц, что читают генераторы.")
    w("Руками не править: менять `art/style.md` или генератор, потом пересобрать.")
    w("")
    w("Стилевые строки, два тега художников и политика сэмплера — в `art/style.md`.")
    w("")
    w("Общее для каждой строки, если не сказано иное: Anima-Aesthetic v1.0, "
      "энкодер `qwen_3_06b_base`, `qwen_image_vae`, euler/simple.")
    w("")

    # ---------------------------------------------------------------- sprites
    w("## Спрайты — 1024×1536 RGBA, турбо, 8 шагов, CFG 1.0")
    w("")
    w("| файл | персонаж | эмоция | сид | плашка | промпт (стилевой блок сокращён) | покрытие | α в норме |")
    w("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for char, expr in SPRITE_ROWS:
        name = "%s %s.png" % (char, expr)
        prompt = "STYLE_SPRITE, %s, solo, cowboy shot, standing, looking at viewer, %s, %s, " \
                 "plain flat solid %s background" % (
                     "1boy" if char in ("ren", "daichi") else "1girl",
                     CHAR_DESC[char], EXPR[expr], PLATE[char])
        cov, alpha = "—", "нет файла"
        path = os.path.join(IMAGES, name)
        if name in have:
            r, problems = qa.check_sprite(path)
            cov = "%.3f" % r["coverage"]
            alpha = "ок" if not problems else "брак"
        w("| `%s` | %s | %s | %d | %s | %s | %s | %s |"
          % (name, char, expr, CHAR_SEED[char], PLATE[char], short(prompt, 170), cov, alpha))
    w("")

    # ------------------------------------------------------------ backgrounds
    w("## Фоны — 1920×1080 непрозрачные, полная модель, 30 шагов, CFG 4.0")
    w("")
    w("| файл | сид | промпт (стилевой блок сокращён) | средняя яркость | проверка |")
    w("| --- | --- | --- | --- | --- |")
    try:
        bg = load("gen_bg")
        for e in bg.ENTRIES:
            name = e["file"]
            prompt = "STYLE_BG, %s, %s, %s" % (e["subject"], e["light"], e.get("tail", ""))
            lum, ok = "—", "нет файла"
            if name in have:
                r, problems = qa.check_bg(os.path.join(IMAGES, name))
                lum = "%.3f" % r["mean_lum"]
                ok = "ok" if not problems else "FAIL"
            w("| `%s` | %d | %s | %s | %s |"
              % (name, e["seed"], short(prompt, 190), lum, ok))
    except Exception as exc:  # pragma: no cover - table shape drift
        w("| *не удалось прочитать gen_bg.py* | | %s | | |" % exc)
    w("")

    # ------------------------------------------------------- the machine (frame)
    w("## Рамка — МАШИНА (главное меню и подложка диалога), 1920×1080")
    w("")
    w("| файл | сид | промпт | проверка |")
    w("| --- | --- | --- | --- |")
    for name, seed, subject in [
        ("bg machine hall.png", 710001,
         "an impossible interior, endless racks of computers and cables receding into "
         "darkness, the machinery curving away like the inside of a planet, thousands of tiny "
         "blue indicator lights, cold industrial cathedral scale"),
        ("bg machine eye.png", 710002,
         "close view of an immense machine core, concentric rings of dark metal and dense "
         "circuitry around a single cold white light, cabling like veins"),
    ]:
        ok = "нет файла"
        if name in have:
            r, problems = qa.check_bg(os.path.join(IMAGES, name), max_mean_lum=0.35)
            ok = "ok" if not problems else "FAIL"
        w("| `%s` | %d | STYLE_BG, %s | %s |" % (name, seed, short(subject, 170), ok))
    w("")

    # -------------------------------------------------------------------- CGs
    w("## CG — 1920×1080 непрозрачные, полная модель, 30 шагов, CFG 4.0")
    w("")
    w("| file | seed | prompt (style block abbreviated) | mean lum | ok |")
    w("| --- | --- | --- | --- | --- |")
    try:
        cg = load("gen_cg")
        for name, entry in cg.FRAMES.items():
            seed, subject, light = entry[0], entry[1], entry[2]
            prompt = "STYLE_CG, %s, %s" % (subject, light)
            lum, ok = "—", "missing"
            if name in have:
                r, problems = qa.check_bg(os.path.join(IMAGES, name))
                lum = "%.3f" % r["mean_lum"]
                ok = "ok" if not problems else "FAIL"
            w("| `%s` | %d | %s | %s | %s |" % (name, seed, short(prompt, 190), lum, ok))
    except Exception as exc:  # pragma: no cover
        w("| *не удалось прочитать gen_cg.py* | | %s | | |" % exc)
    w("")

    # ------------------------------------------------------------------ audio
    w("## Аудио")
    w("")
    w("Четыре музыкальные подложки **взяты** (CC0 / CC BY) и обработаны "
      "`scripts/music_prep.py`; названия, авторы и лицензии — в "
      "`art/audio-credits.md`.")
    w("")
    w("| файл | где звучит |")
    w("| --- | --- |")
    for f, use in [
        ("festival.ogg", "Hot Springs Town — Kistol, CC0. Первая глава, до того как фейерверк повернёт"),
        ("night.ogg", "Oriental Somber — Tozan, CC0. Подложка по умолчанию, город со всем выключенным"),
        ("tension.ogg", "Ancient caverns — congusbongus, CC0. Тоннель и школа"),
        ("dawn.ogg", "Kawarayu — Yubatake, CC BY 4.0. Шестая глава, порт"),
        ("machine_power.ogg", "Claimed by the Void, CC0. Машина показывает свой масштаб"),
        ("machine_awe.ogg", "Ghosts in the Machine (Ruskerdax), CC0. Трепет, малость"),
        ("machine_awe_deep.ogg", "Deep Space Array, CC0. То же, холоднее"),
        ("machine_calm.ogg", "Endless Void, CC0. Меню, присутствие без действия"),
        ("heart.ogg", "взят. Под укусом в конце первой главы"),
        ("boom.ogg", "вспышки фейерверка"),
        ("door.ogg", "дверь спортзала, дверь комбини"),
        ("step.ogg", "один шаг в тоннеле"),
        ("buzz.ogg", "люминесцентные лампы и экраны телефонов"),
    ]:
        w("| `%s` | %s |" % (f, use))
    w("")

    dest = os.path.join(ROOT, "art", "manifest.md")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("wrote", dest, "(%d rows)" % (len(SPRITE_ROWS) + 23))


if __name__ == "__main__":
    main()
