"""Generate the 20 «Тёплый контур» sprite files into game/images/tokens/.

Five heroines × four emotions, turbo Anima recipe (8 steps, CFG 1.0, 1024×1536, green
plate, VNCCSChromaKey). The seed is fixed per character and shared by her four
emotions, so a set reads as one person whose face changes.

One generation is one frame, per AGENTS.md §2.6 and §5.10: a file that exists is
skipped by existence alone, each file gets exactly one attempt, and qa.py is a
measuring tool — nothing branches on its numbers. `--force` overwrites, and it is
a person's decision; `--report` prints the measurements for frames already on disk.

    python3 art/tools/gen_tk_sprites.py                 # whatever is missing
    python3 art/tools/gen_tk_sprites.py aya kana        # some of them
    python3 art/tools/gen_tk_sprites.py aya --force     # re-render once, overwriting
    python3 art/tools/gen_tk_sprites.py --report        # numbers only, renders nothing

Plates land in art/raw/tk/, keyed PNGs in game/images/tokens/, and a record of
file/prompt/seed/attempt for every file in art/raw/tk/generation_log.json.

Keying runs at tolerance 0.20 rather than the house 0.15. Anima paints the plate
with a vertical gradient of roughly 20 levels between the top and bottom border,
so the darkest corner falls outside a 0.15 threshold and survives keying as an
opaque plate patch. 0.20 removes it on every plate in the set without touching a
clean edge: measured coverage on a reference sprite moves 0.491 -> 0.486.
"""

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

import comfy  # noqa: E402
import qa  # noqa: E402

OUT_DIR = os.path.join(ROOT, "game", "images", "tokens")
RAW_DIR = os.path.join(ROOT, "art", "raw", "tk")
LOG_PATH = os.path.join(RAW_DIR, "generation_log.json")

STYLE_SPRITE = ("masterpiece, best quality, safe, anime illustration, clean lineart, "
                "soft cel shading, cel shaded anime character, 2010s tv anime character design, "
                "@kantoku")

NEG_SPRITE = ("worst quality, low quality, artist name, blurry, jpeg artifacts, "
              "chromatic aberration, 2girls, 2boys, multiple people, crowd, extra limbs, "
              "extra arms, cropped head, out of frame, scenery, landscape, "
              "gradient background, text, watermark, signature, "
              "multiple people, text, watermark, border, frame")

POSE = ("cowboy shot, facing viewer, standing, green background, "
        "plain flat solid green background, simple background, flat even studio lighting")

CHARACTERS = {
    "aya": {
        "seed": 120401,
        "desc": ("soft round face, light brown chin-length hair, warm hazel eyes, "
                 "oversized cream knit sweater, small silver pendant"),
    },
    "rin": {
        "seed": 120402,
        "desc": ("sharp jaw, short black hair tucked behind one ear, dark eyes, "
                 "black hoodie under a grey jacket, small silver earring, "
                 "faint scar on one eyebrow"),
    },
    "kana": {
        "seed": 120403,
        "desc": ("long dark chestnut hair tied low, calm narrow eyes, "
                 "camel wool coat over a black turtleneck, upright posture"),
    },
    "yuki": {
        "seed": 120404,
        "desc": ("short copper hair with a bright clip, wide eyes, "
                 "oversized navy varsity jacket, headphones around the neck"),
    },
    "nao": {
        "seed": 120405,
        "desc": ("straight black hair to the shoulders with a blunt fringe, pale skin, "
                 "downturned eyes, long pale blue cardigan, small frame"),
    },
}

EMOTIONS = {
    "neutral": "neutral expression, calm face, closed mouth, looking at viewer, giving nothing away",
    "warm": "soft half smile, gentle smile, eyes slightly closed, warm expression",
    "guarded": "lips pressed together, closed mouth, looking away, chin down, guarded expression",
    "hurt": "raised inner eyebrows, looking at viewer, parted lips, hurt expression, pained eyes",
}

STEPS, CFG = 8, 1.0
KEY_KW = {"tolerance": 0.20}


def build_prompt(spec, expr_prompt):
    return ", ".join(["1girl, solo", STYLE_SPRITE, spec["desc"], expr_prompt, POSE])


def dest_path(tag, expr):
    return os.path.join(OUT_DIR, "tk %s %s.png" % (tag, expr))


def plate_path(tag, expr):
    return os.path.join(RAW_DIR, "%s_%s_plate.png" % (tag, expr.replace(" ", "_")))


def measure(path):
    return qa.check_sprite(path)


def render(prompt, seed, dest_plate):
    graph = comfy.anima(prompt, NEG_SPRITE, 1024, 1536, seed=seed,
                        steps=STEPS, cfg=CFG, turbo=True, batch=1, prefix="vn/tk_plate")
    comfy.run(graph, dest_plate, timeout=1800)


def key(plate, dest, tag, expr):
    name = comfy.upload(plate, name="tk_%s_%s.png" % (tag, expr.replace(" ", "_")))
    comfy.run(comfy.chroma_key(name, prefix="vn/tk_keyed", **KEY_KW), dest, timeout=1800)


def generate(tag, expr):
    spec = CHARACTERS[tag]
    prompt = build_prompt(spec, EMOTIONS[expr])
    dest, plate = dest_path(tag, expr), plate_path(tag, expr)
    seed = spec["seed"]

    print("\n[%s %s] seed %d" % (tag, expr, seed))
    render(prompt, seed, plate)
    key(plate, dest, tag, expr)
    metrics, problems = measure(dest)
    print("  %-20s coverage %.3f top %.3f bottom %.3f blobs %d green %.4f -> %s"
          % (os.path.basename(dest), metrics.get("coverage", 0), metrics.get("top_margin", 0),
             metrics.get("bottom_margin", 0), metrics.get("components", 0),
             metrics.get("green_fringe", 0), problems or "clean"))
    return {"file": os.path.basename(dest), "character": tag, "emotion": expr,
            "prompt": prompt, "seed": seed, "attempt": 1,
            "status": "rendered", "problems": problems, **metrics}


def report(tags):
    log = {}
    if os.path.exists(LOG_PATH):
        with open(LOG_PATH) as f:
            log = json.load(f)
    rows = []
    for tag in CHARACTERS:
        if tags and tag not in tags:
            continue
        for expr in EMOTIONS:
            path = dest_path(tag, expr)
            if not os.path.exists(path):
                rows.append({"file": os.path.basename(path), "missing": True})
                continue
            metrics, problems = measure(path)
            prev = log.get(os.path.basename(path), {})
            rows.append({"file": os.path.basename(path), "problems": problems,
                         "attempt": prev.get("attempt", 1),
                         "seed": prev.get("seed"), **metrics})
    print("%-20s %-8s %-8s %-7s %8s %8s" % ("file", "attempts", "corners", "head", "green", "cover"))
    for r in rows:
        if r.get("missing"):
            print("%-20s %-8s %-8s %-7s %8s %8s" % (r["file"], "-", "-", "-", "-", "-"))
            continue
        print("%-20s %-8s %-8s %-7s %8.4f %8.3f" %
              (r["file"][:-4], r.get("attempt", 1),
               "yes" if max(r["corners"]) <= 0.02 else "NO",
               "no" if r["top_row_fill"] <= 0.03 else "CUT",
               r["green_fringe"], r["coverage"]))
        for p in r["problems"]:
            print("      . " + p)
    return rows


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("characters", nargs="*", help="one or more of: " + ", ".join(CHARACTERS))
    ap.add_argument("--force", action="store_true", help="overwrite a frame that exists")
    ap.add_argument("--report", action="store_true", help="measure only, render nothing")
    args = ap.parse_args(argv)

    if args.report:
        report(args.characters)
        return 0

    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(RAW_DIR, exist_ok=True)

    log = {}
    if os.path.exists(LOG_PATH):
        with open(LOG_PATH) as f:
            log = json.load(f)

    for tag, spec in CHARACTERS.items():
        if args.characters and tag not in args.characters:
            continue
        for expr in EMOTIONS:
            dest = dest_path(tag, expr)
            if os.path.exists(dest) and not args.force:
                print("skip %-20s exists" % os.path.basename(dest))
                continue
            r = generate(tag, expr)
            log[r["file"]] = r
            with open(LOG_PATH, "w") as f:
                json.dump(log, f, indent=1, sort_keys=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
