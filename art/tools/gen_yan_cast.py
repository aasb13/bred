#!/usr/bin/env python3
"""Generate the sprites of the people «Нож» added after the first pass.

    python3 art/tools/gen_yan_cast.py             # everything missing
    python3 art/tools/gen_yan_cast.py keeper      # one character
    python3 art/tools/gen_yan_cast.py --report    # what is on disk, generate nothing

Separate from `gen_yan_sprites.py` on purpose. That one produced the first
twelve frames on the turbo recipe (8 steps, CFG 1.0) and is frozen: it is the
record of how they were made. This one is the full recipe — 30 steps, CFG 4.0 —
because at CFG 1.0 the negative is never evaluated and Anima draws caption
labels over the face on an empty plate.

A file that already exists is skipped, by `.png` or by `.webp`: `to_webp.py
--prune` deletes the PNG, and checking only for the PNG once re-rendered a
finished set.
"""

import argparse
import json
import os
import sys
import time

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

import comfy  # noqa: E402

OUT_DIR = os.path.join(ROOT, "game", "images", "yan")
RAW_DIR = os.path.join(ROOT, "art", "raw", "yan")
LOG_PATH = os.path.join(RAW_DIR, "generation_log_cast.json")

STYLE_SPRITE = ("masterpiece, best quality, safe, anime illustration, clean lineart, "
                "soft cel shading, cel shaded anime character, 2010s tv anime character "
                "design, @kantoku")

# Anima обучена на манге и на пустой плашке дорисовывает звуковые подписи,
# выноски и ценники — тем охотнее, чем больше в промпте перечислений. Негатив
# здесь с весами: без них модель считает это украшением, а не мусором.
# Anima дорисовывает на пустой плашке «логотип» — строку символов у лица, —
# и штатный негатив серии её не убирает. Рабочее лечение найдено в разборе
# модели (note.com/ai_on_desk, тот же приём в японских гайдах): в негатив надо
# добавить `logo, patreon username, web address, watermark, signature`. Веса
# вида `(text:2)` в Anima не работают — модель их игнорирует, поэтому здесь
# только голые теги.
NEG_SPRITE = ("worst quality, low quality, blurry, jpeg artifacts, chromatic aberration, "
              "sepia, logo, patreon username, web address, watermark, signature, "
              "text, letters, words, speech bubble, comic panel, annotation, label, "
              "character sheet, reference sheet, border, frame, nsfw, nude, "
              "2girls, 2boys, multiple people, crowd, extra limbs, extra arms, "
              "extra fingers, cropped head, out of frame, scenery, landscape, "
              "gradient background, modern clothing, glasses, hat, "
              # Anima заполняет пустую плашку над головой украшениями: корона,
              # рога, ободок. В «Рационе» тот же список уже стоит в негативе.
              "crown, tiara, antlers, horns, halo, wings, headband, hair ornament, "
              "hair clip, flowers in hair, ornament, accessory")

POSE = ("cowboy shot, standing, facing viewer, arms at sides, plain flat solid green "
        "background, simple background, flat even studio lighting, whole head inside the "
        "frame with clear green space above the hair, nothing cropped at any edge")

W, H = 768, 1152
FINAL_W, FINAL_H = 1024, 1536
STEPS, CFG, SAMPLER = 30, 4.5, "er_sde"

CHARACTERS = {
    "keeper": {
        "gender": "1boy",
        "seed": 440409,
        # Слово «crown» в описании лысины модель поняла буквально и нарисовала
        # ему корону на голове. Лысина описывается без этого слова.
        "desc": ("a heavy middle-aged man, receding hairline, bald on top with grey hair at "
                 "the temples, thick jowls, small squinting eyes, a greasy white apron over "
                 "a brown wool tunic, a leather purse at his belt, broad thick fingers"),
        "frames": ["neutral", "warm"],
    },
    "taverner": {
        "gender": "1boy",
        "seed": 440413,
        # Никаких чисел в описании: в турбо-кадре этого человека Anima нарисовала
        # поверх плашки цифру «45» — она прочитала возраст из промпта как надпись.
        "desc": ("a middle aged townsman, grey brown hair cut short, a calm broad face, a "
                 "short beard, a clean undyed linen shirt with the sleeves rolled to the "
                 "elbow, a stained work apron over it, a wooden ladle held down at his side"),
        "frames": ["neutral"],
    },
    "shopman": {
        "gender": "1boy",
        "seed": 440411,
        "desc": ("a well fed townsman of about fifty, short grey beard, hair combed back, "
                 "a clean dark blue wool tunic under a spotless white linen apron, a wide "
                 "leather belt, ink stained fingers, a wooden ruler held down at his side"),
        "frames": ["neutral"],
    },
    "boy": {
        "gender": "1boy",
        "seed": 440412,
        "desc": ("a skinny young boy of about ten, child, short brown hair, freckles, a "
                 "patched grey linen shirt and an oversized white apron hanging past his "
                 "knees, bare feet, a smudge of ink on one hand"),
        "frames": ["neutral"],
    },
}

EMOTIONS = {
    "neutral": "neutral expression, calm face, closed mouth, looking at viewer, giving nothing away",
    "warm": "soft half smile, eyes slightly closed, warm satisfied expression",
}


def dest_for(tag, expr):
    return os.path.join(OUT_DIR, "%s %s.png" % (tag, expr))


def exists(path):
    return os.path.exists(path) or os.path.exists(path[:-4] + ".webp")


def build_prompt(tag, expr):
    spec = CHARACTERS[tag]
    return ", ".join(["%s, solo" % spec["gender"], STYLE_SPRITE, spec["desc"],
                      EMOTIONS[expr], POSE])


def key_and_store(plate_path, dest, tag, expr):
    name = comfy.upload(plate_path, name="yan_%s_%s.png" % (tag, expr))
    keyed = dest + ".keyed"
    comfy.run(comfy.chroma_key(name, prefix="vn/yan_keyed"), keyed, timeout=1800)
    im = Image.open(keyed).convert("RGBA")
    if im.size != (FINAL_W, FINAL_H):
        im = im.resize((FINAL_W, FINAL_H), Image.LANCZOS)
    tmp = dest + ".part"
    im.save(tmp, "PNG")
    os.replace(tmp, dest)
    os.remove(keyed)


def load_log():
    try:
        with open(LOG_PATH) as f:
            return json.load(f)
    except (FileNotFoundError, ValueError):
        return {}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("characters", nargs="*", help="one or more of: " + ", ".join(CHARACTERS))
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args(argv)

    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(RAW_DIR, exist_ok=True)
    log = load_log()

    for tag, spec in CHARACTERS.items():
        if args.characters and tag not in args.characters:
            continue
        for expr in spec["frames"]:
            dest = dest_for(tag, expr)
            if exists(dest):
                print("skip (exists): %s" % os.path.basename(dest), flush=True)
                continue
            if args.report:
                print("missing: %s" % os.path.basename(dest))
                continue
            plate = os.path.join(RAW_DIR, "%s_%s_plate.png" % (tag, expr))
            prompt = build_prompt(tag, expr)
            print("gen seed %d: %s" % (spec["seed"], os.path.basename(dest)), flush=True)
            t0 = time.time()
            comfy.run(comfy.anima(prompt, NEG_SPRITE, W, H, spec["seed"],
                                  steps=STEPS, cfg=CFG, turbo=False, sampler=SAMPLER,
                                  prefix="vn/yan_plate"),
                      plate, timeout=1800)
            key_and_store(plate, dest, tag, expr)
            elapsed = time.time() - t0
            log[os.path.basename(dest)] = {
                "file": os.path.basename(dest), "character": tag, "emotion": expr,
                "prompt": prompt, "seed": spec["seed"], "steps": STEPS, "cfg": CFG,
                "render_s": round(elapsed, 1)}
            with open(LOG_PATH, "w") as f:
                json.dump(log, f, indent=1, sort_keys=True, ensure_ascii=False)
            print("  %.0fs" % elapsed, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
