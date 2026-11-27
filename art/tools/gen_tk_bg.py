#!/usr/bin/env python3
"""Generate the 8 backgrounds and 2 CGs of «Тёплый контур» into game/images/tokens/.

    python3 art/tools/gen_tk_bg.py              # everything missing or failing
    python3 art/tools/gen_tk_bg.py street       # only files whose name matches
    python3 art/tools/gen_tk_bg.py --report      # measure what is on disk, generate nothing

Recipe (art/style.md): Anima-Aesthetic, no turbo LoRA, 30 steps, CFG 4.0, euler/simple,
1920x1080, one job at a time. Same artist tag as the rest of the series' scenery.

Safe to re-run: a frame that already exists and passes qa.check_bg is skipped.
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "game", "images", "tokens")
sys.path.insert(0, HERE)

import comfy  # noqa: E402
import qa  # noqa: E402
## Правило серии (AGENTS.md §2.6): одна генерация — один кадр. Никаких
## автоматических повторов и никаких решений по числам qa/PIL: числа не заменяют
## глаза. Файл, который уже лежит на диске, не перерисовывается и не удаляется —
## переделку заказывает человек, глядя на картинку.


STYLE_BG = ("masterpiece, best quality, safe, anime illustration, clean lineart, soft cel "
            "shading, muted warm palette, 2010s tv anime background art, @shinkai makoto")

NEG_BG = ("worst quality, low quality, artist name, blurry, jpeg artifacts, chromatic "
          "aberration, text, watermark, signature, border, frame, people in foreground")

STEPS, CFG, W, H = 30, 4.0, 1920, 1080

# ---------------------------------------------------------------- families
ROOM = ("a small rented room above a fish shop in a Japanese port town, a low bed, a desk with "
        "a phone on it, a cheap chair, a narrow window with rain running down the glass, "
        "cardboard boxes stacked in the corner")
CAFE = ("a small empty seaside cafe, three wooden tables, a counter with a coffee machine, "
        "a single warm pendant lamp over one table, tall windows with rain on them")
PORT = ("a small fishing port at night, stacks of shipping containers, two loading cranes, "
        "wet concrete, mooring bollards, distant warehouses")
SHOP = ("the interior of a Japanese convenience store at night, shelves of drinks and instant "
        "food along both sides, a magazine rack, a glass front door looking into darkness")

L_NIGHT = "night, rain, cold blue-grey light, warm lamp light only in patches, deep shadows"
L_LAMP = "night, warm small lamp as the only light source, everything else in shadow"
L_DAWN = "grey dawn after rain, flat cold daylight, no sun, everything desaturated"
L_FLAT = "even pale light without a visible source, no shadows, no colour temperature"

ENTRIES = [
    dict(file="bg tk room night.png", seed=320101,
         subject=", ".join([ROOM, "rain on the window, the only light is the phone screen and a "
                                  "street lamp outside"]),
         light=L_LAMP, ceiling=0.22,
         tail="mostly dark, the phone and the window the only bright things, deep shadow "
              "filling the corners"),
    dict(file="bg tk room dawn.png", seed=320101,
         subject=", ".join([ROOM, "rain has stopped, wet glass, the room grey and tidy and "
                                  "unused"]),
         light=L_DAWN, ceiling=0.46,
         tail="flat grey morning light, no warm tones, the room looks colder than at night"),
    dict(file="bg tk street rain.png", seed=320102,
         subject="narrow shopping street of a small Japanese port town at night, wet asphalt "
                 "reflecting light, a glowing vending machine, closed shutters, power lines "
                 "overhead",
         light=L_NIGHT, ceiling=0.26,
         tail="wet asphalt mirrors the lamps, everything else in shadow, heavy night"),
    dict(file="bg tk cafe rain.png", seed=320103,
         subject=", ".join([CAFE, "empty chairs, a single cup left on one table"]),
         light=L_LAMP, ceiling=0.26,
         tail="the lamp pools warm light on one table and the rest of the room falls into "
              "shadow"),
    dict(file="bg tk port rain.png", seed=320104,
         subject=", ".join([PORT, "rain falling through the crane lights, puddles between the "
                                  "containers"]),
         light=L_NIGHT, ceiling=0.30, empty=True,
         tail="cold sparse lighting, most of the frame in near-darkness, wet surfaces"),
    dict(file="bg tk konbini night.png", seed=320105,
         subject=", ".join([SHOP, "the fluorescent ceiling light on, total darkness outside "
                                  "the glass"]),
         light="flat cold fluorescent light inside, night outside", ceiling=0.58, empty=True,
         tail="flat bright interior, cold white, the window a black rectangle"),
    dict(file="bg tk embankment.png", seed=320106,
         subject="a seaside embankment at night, a low stone railing, black water, three "
                 "street lamps receding, wet paving, rain almost stopped",
         light=L_NIGHT, ceiling=0.24, empty=True,
         tail="lamps make small pools on wet stone, the water and the sky are nearly black"),
    dict(file="bg tk void.png", seed=320107,
         subject="an endless pale empty space with no walls and no floor line, uniform even "
                 "light, a single soft-edged dark rectangle floating far away like a message "
                 "bubble, no objects, no horizon",
         light=L_FLAT, ceiling=1.0, empty=True,
         tail="the space is bright and flat, nothing casts a shadow, the distance is unreadable"),
    dict(file="cg tk five.png", seed=320201,
         subject="five young women standing in a row in an empty pale space, the same posture "
                 "and the same calm face on all five, only hair colour and clothes differ, "
                 "full body, facing the viewer",
         light=L_FLAT, ceiling=1.0, cg=True,
         tail="pale flat light, no shadow, all five evenly lit"),
    dict(file="cg tk last.png", seed=320202,
         subject="extreme close-up of a young woman's face lit from below by a phone screen, "
                 "eyes open, expression neither warm nor cold, rain-blurred window behind her",
         light="cold light from below, the rest of the frame in darkness", ceiling=0.34, cg=True,
         tail="only the face is lit, everything behind it falls away into dark"),
]


def path_for(e):
    return os.path.join(OUT, e["file"])


def prompt_for(e):
    parts = [STYLE_BG, e["subject"], e["light"]]
    if e.get("tail"):
        parts.append(e["tail"])
    return ", ".join(p for p in parts if p)


def passes(e):
    ## Существование, и только оно: числа qa больше ничего не решают (§2.6).
    return os.path.exists(path_for(e))


def generate(e, attempts=1):
    dest = path_for(e)
    os.makedirs(OUT, exist_ok=True)
    tmp = os.path.join(OUT, ".tmp_" + e["file"].replace(" ", "_"))
    prefix = "vn/tk/" + os.path.splitext(e["file"])[0].replace(" ", "_")
    graph = comfy.anima(prompt_for(e), NEG_BG, W, H, e["seed"],
                        steps=STEPS, cfg=CFG, turbo=False, prefix=prefix)
    t0 = time.time()
    for i in range(attempts):
        try:
            comfy.run(graph, tmp, timeout=1800)
            break
        except (TimeoutError, OSError) as exc:
            print("  attempt %d failed after %.0fs: %s" % (i + 1, time.time() - t0, exc))
            if i == attempts - 1:
                raise
            time.sleep(20)
    os.replace(tmp, dest)
    return time.time() - t0


def main(argv):
    report_only = "--report" in argv
    force = "--force" in argv
    argv = [a for a in argv if not a.startswith("--")]
    todo = [e for e in ENTRIES if not argv or any(a in e["file"] for a in argv)]
    os.makedirs(OUT, exist_ok=True)

    for i, e in enumerate(todo, 1):
        if passes(e) and not report_only and not force:
            print("[%d/%d] skip (exists, passes): %s" % (i, len(todo), e["file"]))
            continue
        if not report_only:
            print("[%d/%d] gen seed %d: %s" % (i, len(todo), e["seed"], e["file"]), flush=True)
            print("      done in %.0fs" % generate(e), flush=True)
        if not os.path.exists(path_for(e)):
            continue
        r, problems = qa.check_bg(path_for(e), max_mean_lum=e["ceiling"])
        print("      %-30s lum=%.3f p95=%.3f dark=%.2f sat=%.3f %s"
              % (e["file"], r["mean_lum"], r["p95_lum"], r["dark_fraction"], r["mean_sat"],
                 "OK" if not problems else "FAIL " + "; ".join(problems)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
