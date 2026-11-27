"""Generate the 37 «Ночь фейерверков» sprite files into game/images/fw/.

One command, safe to re-run: a file that already exists and passes qa.check_sprite
is skipped. Per-file prompt modifiers are chosen from the qa problems of the
previous attempt, so a re-run fixes only what is actually broken.

    python3 art/tools/gen_sprites.py                 # every character
    python3 art/tools/gen_sprites.py ren             # one character
    python3 art/tools/gen_sprites.py ren --force     # regenerate even if ok

Plates land in art/raw/fw/, keyed PNGs in game/images/fw/, and a record of
prompt/seed/attempt for every file in art/raw/fw/generation_log.json.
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

OUT_DIR = os.path.join(ROOT, "game", "images", "fw")
RAW_DIR = os.path.join(ROOT, "art", "raw", "fw")
LOG_PATH = os.path.join(RAW_DIR, "generation_log.json")

STYLE_SPRITE = ("masterpiece, best quality, safe, anime illustration, clean lineart, "
                "soft cel shading, cel shaded anime character, 2010s tv anime character design, "
                "@kantoku")

NEG_SPRITE = ("worst quality, low quality, artist name, blurry, jpeg artifacts, "
              "chromatic aberration, 2girls, 2boys, multiple people, crowd, extra limbs, "
              "extra arms, cropped head, out of frame, scenery, landscape, "
              "gradient background, text, watermark, signature")

SKELETON = ("cowboy shot, standing, looking at viewer, arms at sides, straight-on front view, "
            "centered composition, figure fills the frame from mid-thigh to the top of the head, "
            "{plate}, simple background, flat even studio lighting")

PLATE = {
    "green": "plain flat solid green background",
    "blue": "plain flat solid blue background",
}

CHARACTERS = {
    "ren": {
        "gender": "1boy",
        "seed": 110401,
        "plate": "green",
        "desc": ("teenage boy, 17 years old, short messy black hair, grey eyes, lean build, "
                 "tired watchful face, dark navy yukata with thin white vertical stripes, obi belt"),
    },
    "hinata": {
        "gender": "1girl",
        "seed": 110402,
        "plate": "green",
        "desc": ("teenage girl, 17 years old, warm brown hair in a short high ponytail, amber eyes, "
                 "athletic shoulders, open friendly face, coral yukata with small sunflower print, "
                 "obi belt"),
    },
    "kaede": {
        "gender": "1girl",
        "seed": 110403,
        "plate": "green",
        "desc": ("teenage girl, 17 years old, long straight black hair, thin silver-framed glasses, "
                 "narrow sharp eyes, upright posture, deep indigo yukata with faint asanoha pattern, "
                 "obi belt"),
    },
    "daichi": {
        "gender": "1boy",
        "seed": 110404,
        "plate": "blue",
        "desc": ("teenage boy, 17 years old, short spiky brown hair, broad shoulders, thick eyebrows, "
                 "wide mouth, dark green yukata with sleeves pushed up, bare forearms, obi belt"),
    },
    "mio": {
        "gender": "1girl",
        "seed": 110405,
        "plate": "green",
        "desc": ("young girl, 10 years old, short black hair with a small white hairpin, "
                 "large dark eyes, small frame, pale yellow yukata with tiny floral print, obi belt"),
    },
}

EXPRESSIONS = {
    "neutral": "neutral expression, calm face, closed mouth",
    "happy": "happy, smile, open mouth, cheerful",
    "sad": "sad, frown, downcast eyes, hurt expression",
    "angry": "angry, furrowed brow, gritted teeth, glaring",
    "surprised": "surprised, wide eyes, open mouth, raised eyebrows",
    "shy": "blushing, embarrassed, looking away, shy smile",
    "thinking": "thinking, hand on chin, looking up, serious expression",
}

EXTRAS = {
    ("hinata", "pale"): "pale skin, sickly, exhausted, half-lidded eyes, sweat, blank stare",
    ("daichi", "serious"): "serious expression, closed mouth, determined, jaw set, no smile",
}

STEPS, CFG = 8, 1.0
MAX_ATTEMPTS = 5


def targets(characters):
    out = []
    for tag, spec in CHARACTERS.items():
        if characters and tag not in characters:
            continue
        for expr in EXPRESSIONS:
            out.append((tag, expr, EXPRESSIONS[expr]))
        for (ctag, expr), prompt in EXTRAS.items():
            if ctag == tag:
                out.append((tag, expr, prompt))
    return out


def build_prompt(spec, expr_prompt, mods):
    parts = ["%s, solo" % spec["gender"]]
    if "lead" in mods:
        parts[0] = "1boy, solo, solo focus" if spec["gender"] == "1boy" else \
                   "1girl, solo, solo focus"
    parts.append(STYLE_SPRITE)
    plate = PLATE[spec["plate"]]
    if "hardplate" in mods:
        plate += ", no shading on background, uniform flat single colour background"
    parts.append(SKELETON.format(plate=plate))
    if "headroom" in mods:
        parts.append("a little empty space above the head, full head and hair visible")
    if "bigger" in mods:
        parts.append("large figure, upper body prominent, medium shot")
    if "smaller" in mods:
        parts.append("full body visible, more space around the figure")
    parts.append(spec["desc"])
    parts.append(expr_prompt)
    return ", ".join(parts)


def next_mods(mods, problems, metrics):
    """Map qa problems onto prompt modifiers, never dropping one already applied."""
    m = set(mods)
    text = " | ".join(problems)
    if any(k in text for k in ("corners", "alpha", "fringe", "blob", "scattered")):
        m.add("hardplate")
    if "blob" in text or "separate" in text:
        m.add("lead")
    if "head is cut off" in text:
        m.add("headroom")
    if "too low" in text or metrics.get("coverage", 1) < 0.15:
        m.add("bigger")
    if metrics.get("coverage", 0) > 0.60:
        m.add("smaller")
    if metrics.get("bottom_margin", 0) > 0.12:
        m.add("bigger")
    if not m - set(mods):
        m.add("hardplate")
    return sorted(m)


def measure(path):
    metrics, problems = qa.check_sprite(path)
    score = len(problems) * 10 + abs(metrics.get("coverage", 0) - 0.547) * 5
    return metrics, problems, score


def render(tag, expr, spec, expr_prompt, mods, dest):
    prompt = build_prompt(spec, expr_prompt, mods)
    raw_name = "%s_%s_0.png" % (tag, expr.replace(" ", "_"))
    raw_path = os.path.join(RAW_DIR, raw_name)
    graph = comfy.anima(prompt, NEG_SPRITE, 1024, 1536, seed=spec["seed"],
                        steps=STEPS, cfg=CFG, turbo=True, prefix="vn/fw_plate")
    for attempt in range(3):
        try:
            comfy.run(graph, raw_path, timeout=1800)
            break
        except TimeoutError:
            if attempt == 2:
                raise
            time.sleep(20)
    name = comfy.upload(raw_path, name="fw_%s_%s.png" % (tag, expr.replace(" ", "_")))
    kg = comfy.chroma_key(name, prefix="vn/fw_keyed")
    comfy.run(kg, dest, timeout=1800)
    return prompt


def generate(tag, expr, expr_prompt, force):
    spec = CHARACTERS[tag]
    dest = os.path.join(OUT_DIR, "%s %s.png" % (tag, expr))
    if os.path.exists(dest) and not force:
        metrics, problems, _ = measure(dest)
        if not problems:
            print("skip %-22s already ok  coverage %.3f" % (os.path.basename(dest),
                                                            metrics["coverage"]))
            return {"file": os.path.basename(dest), "status": "skipped", **metrics}

    mods = []
    best = None
    for attempt in range(1, MAX_ATTEMPTS + 1):
        tmp = dest + ".part"
        prompt = render(tag, expr, spec, expr_prompt, mods, tmp)
        metrics, problems, score = measure(tmp)
        os.replace(tmp, dest)
        print("  attempt %d %-22s mods=%s coverage %.3f top %.3f bottom %.3f blobs %d "
              "gfringe %.3f bfringe %.3f -> %s"
              % (attempt, os.path.basename(dest), mods or "-", metrics.get("coverage", 0),
                 metrics.get("top_margin", 0), metrics.get("bottom_margin", 0),
                 metrics.get("components", 0), metrics.get("green_fringe", 0),
                 metrics.get("blue_fringe", 0), "PASS" if not problems else problems))
        if best is None or score < best[0]:
            best = (score, attempt, metrics, problems, prompt, list(mods))
        if not problems:
            break
        mods = next_mods(mods, problems, metrics)

    score, attempt, metrics, problems, prompt, used = best
    if problems and attempt < MAX_ATTEMPTS:
        # the last attempt was worse than an earlier one; re-render the best prompt
        render(tag, expr, spec, expr_prompt, used, dest)
        metrics, problems, score = measure(dest)
    return {"file": os.path.basename(dest), "status": "fail" if problems else "ok",
            "problems": problems, "attempts": attempt, "mods": used,
            "seed": spec["seed"], "plate": spec["plate"], "prompt": prompt, **metrics}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("characters", nargs="*", help="one or more of: " + ", ".join(CHARACTERS))
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args(argv)

    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(RAW_DIR, exist_ok=True)

    log = {}
    if os.path.exists(LOG_PATH):
        with open(LOG_PATH) as f:
            log = json.load(f)

    results = []
    for tag, expr, expr_prompt in targets(args.characters):
        print("\n[%s %s] seed %d plate %s" % (tag, expr, CHARACTERS[tag]["seed"],
                                              CHARACTERS[tag]["plate"]))
        r = generate(tag, expr, expr_prompt, args.force)
        results.append(r)
        log[r["file"]] = r
        with open(LOG_PATH, "w") as f:
            json.dump(log, f, indent=1, sort_keys=True)

    print("\n%-24s %-5s %6s %6s %6s %5s %6s %6s" %
          ("file", "res", "cover", "top", "bottom", "blob", "green", "blue"))
    failed = 0
    for r in results:
        bad = r["status"] == "fail"
        failed += bad
        print("%-24s %-5s %6.3f %6.3f %6.3f %5d %6.3f %6.3f" %
              (r["file"][:-4], "FAIL" if bad else "ok", r.get("coverage", 0),
               r.get("top_margin", 0), r.get("bottom_margin", 0), r.get("components", 0),
               r.get("green_fringe", 0), r.get("blue_fringe", 0)))
        for p in r.get("problems", []):
            print("      - " + p)

    cover = {}
    for r in results:
        tag = r["file"].split(" ")[0]
        cover.setdefault(tag, []).append(r.get("coverage", 0))
    for tag, vals in cover.items():
        if len(vals) > 1:
            spread = max(vals) - min(vals)
            print("coverage spread %-7s %.3f (min %.3f max %.3f) %s" %
                  (tag, spread, min(vals), max(vals), "OK" if spread <= 0.10 else "WIDE"))

    print("\n%d files, %d failed" % (len(results), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
