"""Generate the six «Ночь фейерверков» CGs into game/images/fw/.

One command, idempotent: a file that already exists and passes QA is skipped.

    python3 art/tools/gen_cg.py                 # generate whatever is missing
    python3 art/tools/gen_cg.py --only bite     # just the frames whose name matches
    python3 art/tools/gen_cg.py --force bite    # re-render even if it passes

Recipe is fixed by art/style.md: Anima-Aesthetic v1.0, no turbo LoRA, 30 steps,
CFG 4.0, euler/simple, 1920x1080. Prompt = STYLE_CG + subject + lighting clause.
The two horror beats (bite, tunnel dark) must measure mean luminance < 0.15, so
they get one automatic retry with a darkness clause appended if the first pass
comes back lit — the scene words alone lose to Anima's default studio lighting.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import comfy
import qa

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "game", "images", "fw")

STYLE_CG = ("masterpiece, best quality, safe, anime illustration, clean lineart, "
            "soft cel shading, cinematic wide shot, 2010s tv anime key visual, @shinkai makoto")

NEG_BG = ("worst quality, low quality, artist name, blurry, jpeg artifacts, "
          "chromatic aberration, text, watermark, signature, border, frame, "
          "people in foreground")

DARK_CLAUSE = "underexposed, most of the frame in shadow, single light source"

# filename -> (seed, subject, lighting clause, max mean luminance)
FRAMES = {
    "cg fw fireworks crowd.png": (
        415101,
        "five teenagers in yukata seen from behind and the side on the festival street, "
        "faces lifted to a huge firework, lantern light on their shoulders",
        "warm lantern light from below, fireworks overhead, faces lifted",
        0.42,
    ),
    "cg fw bite.png": (
        415102,
        "close view in near darkness, a young woman's forearm and shoulder, "
        "teeth marks and blood, another hand gripping her sleeve, no faces",
        "almost no light, one hard rim light, the rest in shadow",
        0.15,
    ),
    "cg fw tunnel dark.png": (
        415103,
        "inside the tunnel with no light at all, a hand flat on the concrete wall, "
        "the faintest red glow far ahead, faces hidden",
        "near-total darkness, one faint red glow far ahead",
        0.15,
    ),
    "cg fw gym door.png": (
        415104,
        "the school gym door from the corridor side, wire-mesh window, "
        "several silhouettes behind the glass refusing to open, one eye at the mesh",
        "cold light behind the door, silhouettes, the corridor side in darkness",
        0.42,
    ),
    "cg fw port farewell.png": (
        415105,
        "dawn at the port, a white boat pulling away from the quay, "
        "a teenage boy standing alone at the edge with his back to the camera, pink water",
        "dawn, low pink sun on water, the figure in silhouette",
        0.42,
    ),
    "cg fw mio flashlight.png": (
        415106,
        "a small girl on the concrete breakwater at sunrise holding a cheap flashlight "
        "switched on, its weak beam visible in the morning air, "
        "she is looking at it, not at the sea",
        "sunrise, weak flashlight beam visible in the air, small girl seen from a distance",
        0.42,
    ),
}


def prompt_for(subject, lighting, dark_boost=False):
    parts = [STYLE_CG, subject, lighting]
    if dark_boost:
        parts.append(DARK_CLAUSE)
    return ", ".join(parts)


def render(name, seed, subject, lighting, max_lum, dark_boost=False):
    path = os.path.join(OUT, name)
    graph = comfy.anima(prompt_for(subject, lighting, dark_boost), NEG_BG,
                        width=1920, height=1080, seed=seed,
                        steps=30, cfg=4.0, turbo=False, prefix="vn/fw_cg")
    for attempt in (1, 2):
        try:
            comfy.run(graph, path, timeout=1800)
            break
        except TimeoutError:
            if attempt == 2:
                raise
            print("    timeout, requeueing " + name, flush=True)
    r, problems = qa.check_bg(path, max_mean_lum=max_lum)
    return path, r, problems


def passes(path, max_lum):
    if not os.path.exists(path):
        return False
    _, problems = qa.check_bg(path, max_mean_lum=max_lum)
    return not problems


def main(argv):
    force = "--force" in argv
    only = None
    if "--only" in argv:
        only = argv[argv.index("--only") + 1]

    os.makedirs(OUT, exist_ok=True)
    failures = []
    for name, (seed, subject, lighting, max_lum) in FRAMES.items():
        if only and only.lower() not in name.lower():
            continue
        path = os.path.join(OUT, name)
        if not force and passes(path, max_lum):
            print("skip  " + name + "  (exists and passes)", flush=True)
            continue

        print("gen   " + name + "  seed %d" % seed, flush=True)
        path, r, problems = render(name, seed, subject, lighting, max_lum)
        print("      mean_lum %.3f  p95 %.3f  sat %.3f  %s"
              % (r["mean_lum"], r["p95_lum"], r["mean_sat"], problems or "ok"), flush=True)

        dark_blocked = [p for p in problems if "too bright" in p]
        if dark_blocked and max_lum < 0.42:
            print("      too lit for a horror beat, re-rendering with darkness clause", flush=True)
            path, r, problems = render(name, seed, subject, lighting, max_lum, dark_boost=True)
            print("      mean_lum %.3f  p95 %.3f  sat %.3f  %s"
                  % (r["mean_lum"], r["p95_lum"], r["mean_sat"], problems or "ok"), flush=True)

        if problems:
            failures.append((name, problems))

    if failures:
        print("\nFAILED:", flush=True)
        for name, problems in failures:
            print("  " + name, flush=True)
            for p in problems:
                print("    - " + p, flush=True)
        return 1
    print("\nall requested CGs pass", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
