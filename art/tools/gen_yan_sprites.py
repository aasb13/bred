"""Generate the 10 sprite files of «Нож» into game/images/yan/.

Four people, ten frames, one description per character so every set reads as one
person whose face changes. Anima-Aesthetic at the series' sprite recipe — turbo
LoRA, 8 steps, CFG 1.0, green plate — rendered at 768x1152 (2:3, inside the model's
native range), keyed through VNCCSChromaKey and Lanczos'd to the 1024x1536 the
engine's transforms assume.

    python3 art/tools/gen_yan_sprites.py               # missing files only
    python3 art/tools/gen_yan_sprites.py yan           # one character
    python3 art/tools/gen_yan_sprites.py --only yan:cold ijik:grin

Per AGENTS.md §2.6 an existing file is skipped, a frame is rendered once, and
nothing re-renders on a measurement.
"""

import argparse
import json
import os
import sys
import time

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)

import comfy  # noqa: E402

OUT_DIR = os.path.join(ROOT, "game", "images", "yan")
RAW_DIR = os.path.join(ROOT, "art", "raw", "yan")
LOG_PATH = os.path.join(RAW_DIR, "generation_log_sprites.json")

STYLE_SPRITE = ("masterpiece, best quality, safe, anime illustration, clean lineart, "
                "soft cel shading, cel shaded anime character, 2010s tv anime character "
                "design, @kantoku")

NEG_SPRITE = ("worst quality, low quality, blurry, jpeg artifacts, chromatic aberration, "
              "text, letters, words, glyphs, annotation, label, caption, arrow, diagram, "
              "character sheet, reference sheet, watermark, signature, border, frame, "
              "2girls, 2boys, multiple people, crowd, extra limbs, extra arms, extra fingers, "
              "cropped head, out of frame, scenery, landscape, gradient background, "
              "modern clothing, glasses, hat")

POSE = ("cowboy shot, standing, facing viewer, arms at sides, plain flat solid green "
        "background, simple background, flat even studio lighting, whole head inside the "
        "frame with clear green space above the hair, nothing cropped at any edge")

W, H = 768, 1152
FINAL_W, FINAL_H = 1024, 1536
# Турбо (8 шагов, CFG 1.0) не оценивает негатив вовсе, а Anima на пустой
# плашке дорисовывает поверх лица подписи с выносками — те самые «иероглифы».
# Поэтому спрайты «Ножа» идут полным рецептом: 30 шагов, CFG 4.0, где негатив
# работает. Пеловы четыре кадра в «Рационе» по той же причине считались так.
STEPS, CFG = 30, 4.0
MAX_ATTEMPTS = 1

CHARACTERS = {
    "ijik": {
        "gender": "1boy",
        "seed": 440402,
        "desc": ("young man, 24 years old, broad shoulders and thick neck, shaggy brown hair, a "
                 "thin pale scar through one eyebrow, stubble, brown leather vest over a dirty "
                 "grey shirt with rolled sleeves, a long knife at the belt, bare forearms"),
    },
    "mother": {
        "gender": "1girl",
        "seed": 440403,
        "desc": ("middle-aged woman, 45 years old, greying brown hair tied back under a dark "
                 "linen headscarf, tired lined face, deep-set eyes, dark brown wool dress with "
                 "a woven belt, a plain wooden cross on a cord at her neck, work-worn hands"),
    },
    "bandit": {
        "gender": "1boy",
        "seed": 440404,
        "desc": ("heavy-set man, 35 years old, shaved head, a long white scar across one cheek, "
                 "broken nose, small hard eyes, ragged fur vest over a rusted chainmail shirt, "
                 "a heavy knife tucked in his belt, thick arms"),
    },
    "bandit2": {
        "gender": "1boy",
        "seed": 440405,
        "desc": ("young man, 22 years old, long greasy black hair tied back badly, thin "
                 "moustache, hollow cheeks, dirty padded jacket over a hemp shirt, a short knife "
                 "in the belt, a rope over one shoulder"),
    },
    "taverner": {
        "gender": "1boy",
        "seed": 440406,
        "desc": ("middle-aged man, 45 years old, short grey-brown hair, calm broad face, short "
                 "beard, clean undyed linen shirt with rolled sleeves, a stained work apron, a "
                 "wooden ladle in one hand"),
    },
    "hostess": {
        "gender": "1girl",
        "seed": 440407,
        "desc": ("woman, 40 years old, brown hair tied back under a white kerchief, round calm "
                 "face, sleeves rolled past the elbow, a dark wool dress with a clean apron, "
                 "flour on her forearms"),
    },
    "keeper": {
        "gender": "1boy",
        "seed": 440409,
        "desc": ("man, 50 years old, bald crown with grey hair at the sides, heavy jowls, small "
                 "squinting eyes, a greasy apron over a brown wool tunic, a leather purse at "
                 "his belt, thick fingers"),
    },
    "cook": {
        "gender": "1girl",
        "seed": 440410,
        "desc": ("woman, 45 years old, plump, red-faced from the stove, brown hair tied up "
                 "under a faded scarf, sleeves rolled to the elbow, a stained apron over a grey "
                 "wool dress, flour on her hands"),
    },
    "neighbour": {
        "gender": "1girl",
        "seed": 440408,
        "desc": ("old woman, 60 years old, thin grey hair under a dark kerchief, deep lined face, "
                 "small sharp eyes, a wool shawl over a dark dress, gnarled hands"),
    },
}

EMOTIONS = {
    "neutral": "neutral expression, calm face, closed mouth, looking at viewer, giving nothing away",
    "warm": "soft half smile, eyes slightly closed, warm satisfied expression",
    "cold": "expressionless, blank stare, lips pressed together, dead eyes, no smile",
    "fear": "wide eyes, raised inner eyebrows, parted lips, frightened expression, sweat",
    "grin": "wide boastful grin, teeth showing, chin raised, proud expression",
    "angry": "furrowed brow, gritted teeth, glaring at viewer, angry expression",
    "surprised": "wide eyes, raised eyebrows, open mouth, taken aback expression",
    "sad": "sad expression, downcast eyes, closed mouth, hurt and tired face",
    "hurt": "pained expression, half-closed eyes, sweat on the forehead, pale skin",
    "thinking": "thinking, eyes turned aside, lips pressed together, uneasy expression",
}

# Рассказчик спрайта не получает: в этой серии первого лица на экране нет
# (Йорн в «Рационе» сделан так же). Его видно только на CG.
PLAN = {
    "ijik": ["grin", "neutral", "angry"],
    "mother": ["neutral", "angry"],
    "bandit": ["neutral", "angry"],
    "bandit2": ["neutral"],
    "taverner": ["neutral"],
    "hostess": ["neutral", "warm"],
    "neighbour": ["neutral"],
}


def build_prompt(tag, expr):
    spec = CHARACTERS[tag]
    return ", ".join(["%s, solo" % spec["gender"], STYLE_SPRITE, spec["desc"],
                      EMOTIONS[expr], POSE])


def key_and_store(plate_path, dest, tag, expr):
    name = comfy.upload(plate_path, name="yan_%s_%s.png" % (tag, expr))
    tmp_keyed = dest + ".keyed"
    comfy.run(comfy.chroma_key(name, prefix="vn/yan_keyed"), tmp_keyed, timeout=1800)
    im = Image.open(tmp_keyed).convert("RGBA")
    if im.size != (FINAL_W, FINAL_H):
        im = im.resize((FINAL_W, FINAL_H), Image.LANCZOS)
    tmp = dest + ".part"
    im.save(tmp, "PNG")
    os.replace(tmp, dest)
    os.remove(tmp_keyed)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("characters", nargs="*", help="one or more of: " + ", ".join(CHARACTERS))
    ap.add_argument("--only", nargs="+", default=None, help="tag:emotion pairs, forced")
    args = ap.parse_args(argv)

    only = None
    if args.only:
        only = set()
        for value in args.only:
            tag, _, expr = value.partition(":")
            if tag not in CHARACTERS or expr not in EMOTIONS:
                raise SystemExit("--only wants tag:emotion, got %r" % value)
            only.add((tag, expr))

    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(RAW_DIR, exist_ok=True)

    log = {}
    if os.path.exists(LOG_PATH):
        with open(LOG_PATH) as f:
            log = json.load(f)

    for tag, plan in PLAN.items():
        if args.characters and tag not in args.characters:
            continue
        spec = CHARACTERS[tag]
        for expr in plan:
            if only is not None and (tag, expr) not in only:
                continue
            dest = os.path.join(OUT_DIR, "%s %s.png" % (tag, expr))
            ## Уже сконвертированный спрайт лежит как .webp: PNG удаляет
            ## to_webp --prune, и проверка одного .png перерисовывала готовое.
            if (os.path.exists(dest) or os.path.exists(dest[:-4] + ".webp")) and only is None:
                print("skip (exists): %s" % os.path.basename(dest), flush=True)
                continue
            plate = os.path.join(RAW_DIR, "%s_%s_plate.png" % (tag, expr))
            prompt = build_prompt(tag, expr)
            for attempt in range(1, MAX_ATTEMPTS + 1):
                print("gen seed %d: %s" % (spec["seed"], os.path.basename(dest)), flush=True)
                t0 = time.time()
                comfy.run(comfy.anima(prompt, NEG_SPRITE, W, H, spec["seed"],
                                      steps=STEPS, cfg=CFG, turbo=False,
                                      prefix="vn/yan_plate"),
                          plate, timeout=1800)
                key_and_store(plate, dest, tag, expr)
                elapsed = time.time() - t0
                log[os.path.basename(dest)] = {
                    "file": os.path.basename(dest), "character": tag, "emotion": expr,
                    "prompt": prompt, "seed": spec["seed"], "attempt": attempt,
                    "render_s": round(elapsed, 1), "ok": True}
                with open(LOG_PATH, "w") as f:
                    json.dump(log, f, indent=1, sort_keys=True, ensure_ascii=False)
                print("  %.0fs" % elapsed, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
