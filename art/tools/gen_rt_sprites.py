"""Generate the 12 «Рацион» sprite files into game/images/ration/.

Three crew members x four emotions, turbo Anima recipe (8 steps, CFG 1.0, 1024x1536,
green plate, VNCCSChromaKey). The seed is fixed per character and shared by their four
emotions, so a set reads as one person whose face changes. Per AGENTS.md §5.10 a file is
rendered exactly once: an existing file is skipped, qa.py only measures, and nothing
re-renders on a threshold — a human decides what gets redone.

    python3 art/tools/gen_rt_sprites.py                        # missing files only
    python3 art/tools/gen_rt_sprites.py saya                   # one character
    python3 art/tools/gen_rt_sprites.py --only pel:neutral tess:guarded
                                                               # exactly these, forced
    python3 art/tools/gen_rt_sprites.py pel --force            # regenerate the whole set

Plates land in art/raw/rt/, keyed PNGs in game/images/ration/, and a record of
file/prompt/seed/attempt for every file in art/raw/rt/generation_log_sprites.json.
"""

import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)

import comfy  # noqa: E402
import qa  # noqa: E402

OUT_DIR = os.path.join(ROOT, "game", "images", "ration")
RAW_DIR = os.path.join(ROOT, "art", "raw", "rt")
LOG_PATH = os.path.join(RAW_DIR, "generation_log_sprites.json")

STYLE_SPRITE = ("masterpiece, best quality, safe, anime illustration, clean lineart, "
                "soft cel shading, cel shaded anime character, 2010s tv anime character design, "
                "@kantoku")

NEG_SPRITE = ("worst quality, low quality, artist name, blurry, jpeg artifacts, "
              "chromatic aberration, 2girls, 2boys, multiple people, crowd, extra limbs, "
              "extra arms, cropped head, out of frame, scenery, landscape, "
              "gradient background, text, watermark, signature, "
              "multiple people, text, watermark, border, frame, "
              "second person, child, small figure, miniature person, table, desk, furniture, "
              "sitting, floor, smoke, hat, military cap, police uniform, "
              # Everything the plate kept growing above Pel's hair: chibi figures sitting on
              # the head, smoke puffs, doodled symbols and sparkles. Anima at 8 steps reads
              # `solo` loosely and fills empty space above a head with company.
              "chibi, fairy, doll, figurine, plush, creature, pet, animal on head, "
              "figure on head, face on head, hair ornament, hair clip, hairpin, headband, "
              "crown, antlers, horns, sparkle, sparkles, bubbles, floating objects, "
              "symbols, doodle, swirl, cloud, fumes, smoke puffs, ornament, accessory")

POSE = ("cowboy shot, facing viewer, standing, green background, "
        "plain flat solid green background, simple background, flat even studio lighting")

TURBO = {"turbo": True, "steps": 8, "cfg": 1.0}
# CFG 1.0 means the unconditional branch is never evaluated, so a negative prompt is inert in
# the turbo recipe: whatever is named there does not go away, only the positive text decides.
# A character that keeps rendering something forbidden with a clean prompt gets the full
# recipe, where CFG 4 gives the negative its teeth — 46 s per frame instead of 7.
FULL = {"turbo": False, "steps": 30, "cfg": 4.0}

CHARACTERS = {
    "saya": {
        "gender": "1girl",
        "seed": 420401,
        "desc": ("short dark hair tied back with a frayed band, sharp grey eyes, "
                 "a small burn scar on one forearm, grey work overalls over a striped "
                 "long-sleeve shirt, sleeves rolled up"),
    },
    "pel": {
        "gender": "1boy",
        "seed": 420402,
        # `wide grin` fought the hurt/guarded emotions and `cigarette behind one ear`
        # pulled smoke into a frame that must be clean plate, so both are gone. The
        # framing clause answers the second figure and the table the bare prompt kept
        # drawing across the bottom of the frame.
        "recipe": FULL,
        "desc": ("short sandy hair combed flat, short stubble, one smudge of engine grease on a "
                 "cheek, olive flight jacket with a torn pocket"),
        # `oil stains` (plural, on both cheeks) and a bare `air above the head` were what the
        # plate filled with clutter: the first asked for several marks and got smudges floating
        # clear of his face, the second left a patch of empty green that came back holding
        # chibi figures, puffs and doodled symbols. One smudge on one cheek, and the space
        # above the head is now described as empty and unadorned rather than merely free.
        "framing": ("whole head inside the frame, plain flat green background above the head, "
                    "empty clean background around the figure, standing, "
                    "hands at his sides, clean silhouette"),
    },
    "tess": {
        "gender": "1girl",
        "seed": 420403,
        "desc": ("shoulder-length iron-grey hair, calm narrow eyes, deep lines around the mouth, "
                 "dark blue uniform sweater with a worn courier patch"),
    },
}

# Per-file description overrides. The `guarded` frame came back in a peaked cap and a
# police tunic, the one sprite out of twelve wearing something else, so it loses the word
# `uniform` and asks for a bare head explicitly.
DESC_OVERRIDE = {
    ("tess", "guarded"): ("shoulder-length iron-grey hair, calm narrow eyes, deep lines around "
                          "the mouth, dark blue sweater with a worn courier patch"),
}

EMOTION_EXTRA = {
    ("tess", "guarded"): "bare head, bareheaded",
    # The full recipe drifted to a shaved head on this one emotion; the other three keep
    # his hair, so the frame asks for it again in words rather than trusting `short hair`.
    ("pel", "guarded"): "sandy hair clearly visible on top of his head, hair over the ears",
}

EMOTIONS = {
    "neutral": "neutral expression, calm face, closed mouth, looking at viewer, giving nothing away",
    "warm": "soft half smile, gentle smile, eyes slightly closed, warm expression",
    "hurt": "raised inner eyebrows, looking at viewer, parted lips, hurt expression, pained eyes",
    "guarded": "lips pressed together, closed mouth, looking away, chin down, guarded expression",
}

MAX_ATTEMPTS = 1


def build_prompt(tag, expr, spec):
    parts = ["%s, solo" % spec["gender"], STYLE_SPRITE,
             DESC_OVERRIDE.get((tag, expr), spec["desc"]),
             EMOTIONS[expr], POSE]
    if EMOTION_EXTRA.get((tag, expr)):
        parts.append(EMOTION_EXTRA[(tag, expr)])
    if spec.get("framing"):
        parts.append(spec["framing"])
    return ", ".join(parts)


def measure(path):
    return qa.check_sprite(path)


def render(prompt, seed, plate_path, recipe):
    graph = comfy.anima(prompt, NEG_SPRITE, 1024, 1536, seed=seed,
                        steps=recipe["steps"], cfg=recipe["cfg"], turbo=recipe["turbo"],
                        batch=1, prefix="vn/rt_plate")
    for attempt in range(3):
        try:
            comfy.run(graph, plate_path, timeout=1800)
            return
        except TimeoutError:
            if attempt == 2:
                raise
            time.sleep(20)


def key(plate_path, dest, tag, expr):
    name = comfy.upload(plate_path, name="rt_%s_%s.png" % (tag, expr.replace(" ", "_")))
    kg = comfy.chroma_key(name, prefix="vn/rt_keyed")
    comfy.run(kg, dest, timeout=1800)


def generate(tag, expr, prior_renders=0):
    spec = CHARACTERS[tag]
    dest = os.path.join(OUT_DIR, "rt %s %s.png" % (tag, expr))
    plate_path = os.path.join(RAW_DIR, "%s_%s_plate.png" % (tag, expr.replace(" ", "_")))
    prompt = build_prompt(tag, expr, spec)

    render(prompt, spec["seed"], plate_path, spec.get("recipe", TURBO))
    tmp = dest + ".part"
    key(plate_path, tmp, tag, expr)
    metrics, problems = measure(tmp)
    os.replace(tmp, dest)
    print("  seed %d %-20s coverage %.3f top %.3f bottom %.3f blobs %d green %.4f "
          "corners %s -> %s"
          % (spec["seed"], os.path.basename(dest), metrics.get("coverage", 0),
             metrics.get("top_margin", 0), metrics.get("bottom_margin", 0),
             metrics.get("components", 0), metrics.get("green_fringe", 0),
             [round(c, 3) for c in metrics.get("corners", [])],
             "PASS" if not problems else problems))
    return {"file": os.path.basename(dest),
            "character": tag, "emotion": expr,
            "prompt": prompt, "seed": spec["seed"], "attempt": 1,
            "prior_renders": prior_renders,
            "status": "fail" if problems else "ok",
            "problems": problems, **metrics}


def parse_only(values):
    out = set()
    for value in values:
        tag, _, expr = value.partition(":")
        if tag not in CHARACTERS or expr not in EMOTIONS:
            raise SystemExit("--only wants tag:emotion, got %r" % value)
        out.add((tag, expr))
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("characters", nargs="*", help="one or more of: " + ", ".join(CHARACTERS))
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only", nargs="+", default=None,
                    help="tag:emotion pairs to render even though the file exists")
    args = ap.parse_args(argv)

    only = parse_only(args.only) if args.only else None
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(RAW_DIR, exist_ok=True)

    log = {}
    if os.path.exists(LOG_PATH):
        with open(LOG_PATH) as f:
            log = json.load(f)

    results = []
    for tag, spec in CHARACTERS.items():
        if args.characters and tag not in args.characters:
            continue
        for expr in EMOTIONS:
            if only is not None and (tag, expr) not in only:
                continue
            print("\n[%s %s] seed %d" % (tag, expr, spec["seed"]))
            dest = os.path.join(OUT_DIR, "rt %s %s.png" % (tag, expr))
            force = args.force or only is not None
            if os.path.exists(dest) and not force:
                metrics, problems = measure(dest)
                name = os.path.basename(dest)
                print("skip %-20s already on disk  coverage %.3f" % (name,
                                                                     metrics.get("coverage", 0)))
                results.append({"file": name, "status": "skipped", **metrics,
                                "seed": log.get(name, {}).get("seed", spec["seed"]),
                                "attempt": log.get(name, {}).get("attempt", 1)})
                continue
            prior = log.get(os.path.basename(dest), {}).get("renders", 0) or 0
            r = generate(tag, expr, prior_renders=prior)
            r["renders"] = prior + 1
            results.append(r)
            log[r["file"]] = r
            with open(LOG_PATH, "w") as f:
                json.dump(log, f, indent=1, sort_keys=True)

    print("\n%-16s %-9s %-7s %8s %8s" % ("file", "attempts", "corners", "green", "cover"))
    failed = 0
    for r in results:
        failed += r["status"] == "fail"
        print("%-16s %-9d %-7s %8.4f %8.3f" %
              (r["file"][:-4], r.get("renders", r.get("attempt", 1)),
               "yes" if max(r.get("corners", [1])) <= 0.02 else "NO",
               r.get("green_fringe", 0), r.get("coverage", 0)))
        for p in r.get("problems", []):
            print("      - " + p)

    print("\n%d files, %d failed" % (len(results), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
