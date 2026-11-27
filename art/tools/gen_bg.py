#!/usr/bin/env python3
"""Generate the 17 backgrounds of «Ночь фейерверков» into game/images/fw/.

    python3 art/tools/gen_bg.py                 # every missing/failing frame
    python3 art/tools/gen_bg.py festival        # only files whose name matches
    python3 art/tools/gen_bg.py --report        # print qa numbers, generate nothing

Recipe (art/style.md, sampler policy): Anima-Aesthetic, no turbo LoRA, 30 steps,
CFG 4.0, euler/simple, 1920x1080, one job at a time.

Safe to re-run: a frame that already exists and passes qa.check_bg is skipped.
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "game", "images", "fw")
sys.path.insert(0, HERE)

import comfy  # noqa: E402
import qa  # noqa: E402

STYLE_BG = ("masterpiece, best quality, safe, anime illustration, clean lineart, soft cel "
            "shading, muted warm palette, 2010s tv anime background art, @shinkai makoto")

NEG_BG = ("worst quality, low quality, artist name, blurry, jpeg artifacts, chromatic "
          "aberration, text, watermark, signature, border, frame, people in foreground")

STEPS, CFG, W, H = 30, 4.0, 1920, 1080

# ---------------------------------------------------------------- families
# Pairs share one seed and one street/interior description so the geometry
# does not jump between frames.
FESTIVAL_STREET = ("narrow shopping street of a small seaside town, red paper lanterns strung "
                   "overhead, wooden stalls and shop fronts along both sides, deep sky above "
                   "the rooftops, straight one-point perspective down the street")
KONBINI_ROOM = ("interior of a small Japanese convenience store, shelves of drinks and instant "
                "food along both sides, a magazine rack near the front, a glass front door")
TUNNEL_BODY = ("a road tunnel bored through a hillside, concrete portal and concrete walls, "
               "a rusty warning sign")

L_FEST = "warm lantern light, red and amber, summer evening"
L_AFTER = "dim, smoke in the air, one lantern burning, cold shadows"
L_NIGHT = "night, no electric light, deep shadows, cold desaturated blue, moonlight only"
L_DAWN = "dawn, low sun, pale pink and gold over calm water, long shadows"

ENTRIES = [
    dict(file="bg fw festival dusk.png", seed=220101,
         subject=(", ".join([FESTIVAL_STREET, "blue hour at summer dusk, a few distant "
                             "festival-goers, warm shop light on wet stone, dark blue evening sky"])),
         light=L_FEST,
         tail="half the street already in shadow, dimly lit, the lanterns are the brightest "
              "thing in the frame"),
    dict(file="bg fw festival night.png", seed=220101,
         subject=(", ".join([FESTIVAL_STREET, "full night, lanterns lit but dim, dense crowd as "
                             "dark silhouettes, small fireworks blooming above the rooftops"])),
         light=L_FEST,
         tail="the street is mostly in shadow, deep shadows between the stalls, dark night sky"),
    dict(file="bg fw festival panic.png", seed=220101,
         subject=(", ".join([FESTIVAL_STREET, "the crowd has broken and gone, overturned stalls, "
                             "scattered sandals and a dropped paper fan, spilled food, smoke and "
                             "drifting lanterns, one fallen lantern burning on the stones"])),
         light=L_AFTER,
         tail="deep shadow filling the street, almost no light except the one burning lantern",
         empty=True),
    dict(file="bg fw fireworks sky.png", seed=220102,
         subject="night sky over the town seen from below the rooftops, several large fireworks, "
                 "smoke drifting, silhouetted roof tiles and power lines",
         light=L_FEST, empty=True),
    dict(file="bg fw konbini lit.png", seed=220201,
         subject=(", ".join([KONBINI_ROOM, "fluorescent ceiling light on, the store lit, total "
                             "darkness visible outside the glass door"])),
         light="cold fluorescent light inside, night outside, flat bright interior",
         empty=True),
    dict(file="bg fw konbini dark.png", seed=220201,
         subject=(", ".join([KONBINI_ROOM, "all the lights off, shelves as dark shapes, a thin "
                             "bar of street light through the glass door, faint reflections"])),
         light=L_NIGHT,
         tail="almost black inside, only the thin bar of street light at the door, "
              "the shelves barely readable as shapes",
         empty=True),
    dict(file="bg fw street dark.png", seed=220202,
         subject="narrow residential street of the town, low houses, concrete block walls, a "
                 "vending machine glowing alone at the far end, power lines overhead",
         light=L_NIGHT, empty=True),
    dict(file="bg fw station night.png", seed=220203,
         subject="a small rural train station building, dark windows, a bicycle rack, a rusted "
                 "sign, overgrown weeds between the sleepers",
         light=L_NIGHT, empty=True),
    dict(file="bg fw platform night.png", seed=220204,
         subject="the platform of that station, empty tracks, a single dim lamp, the sea barely "
                 "visible past the far fence",
         light=L_NIGHT, empty=True),
    dict(file="bg fw school night.png", seed=220205,
         subject="a Japanese school building seen from the front gate, dark windows, a chain-link "
                 "fence, a single emergency light over the entrance",
         light=L_NIGHT, empty=True),
    dict(file="bg fw school corridor.png", seed=220206,
         subject="the school corridor, long perspective, cold moonlight through the tall windows "
                 "on the left, polished floor reflecting it, closed classroom doors",
         light=L_NIGHT,
         tail="very dark corridor, almost no light, deep shadow filling the far end, "
              "the moonlight only a thin cold stripe on the floor",
         empty=True),
    dict(file="bg fw gym.png", seed=220207,
         subject="the school gymnasium interior, dark wooden floor, folded equipment, one weak "
                 "emergency light above the stage, high dark ceiling",
         light=L_NIGHT, empty=True),
    dict(file="bg fw tunnel.png", seed=220301,
         subject=(", ".join([TUNNEL_BODY, "the mouth of the tunnel seen from outside, darkness "
                             "beyond, one working sodium lamp inside"])),
         light=L_NIGHT, empty=True),
    dict(file="bg fw tunnel deep.png", seed=220301,
         subject=(", ".join([TUNNEL_BODY, "deep inside the tunnel, faint red emergency lamps "
                             "receding into the dark, a pale distant light at the far end"])),
         light=L_NIGHT, empty=True),
    dict(file="bg fw port dawn.png", seed=220401,
         subject="a small fishing port, a white evacuation boat moored alongside a concrete "
                 "quay, cranes and nets, pink and gold sky over the water",
         light=L_DAWN, empty=True),
    dict(file="bg fw shore dawn.png", seed=220402,
         subject="a concrete breakwater at the edge of the sea, low railing, calm water, the sun "
                 "just above the horizon",
         light=L_DAWN,
         tail="pale and soft, low contrast, thin morning haze, gentle light, not blown out, "
              "the water still dark under a washed-out sky",
         empty=True),
    dict(file="bg fw title.png", seed=220501,
         subject="the town seen from the harbour, fireworks over the rooftops, red lanterns in "
                 "the foreground, dark water",
         light=L_FEST, empty=True, max_lum=0.50),
]


def prompt_for(e):
    p = "%s, %s, %s" % (STYLE_BG, e["subject"], e["light"])
    if e.get("tail"):
        p += ", " + e["tail"]
    if e.get("empty"):
        p += ", no people"
    return p


def max_lum(e):
    return e.get("max_lum", 0.42)


def path_for(e):
    return os.path.join(OUT, e["file"])


def passes(e):
    p = path_for(e)
    if not os.path.exists(p):
        return False
    _, problems = qa.check_bg(p, max_mean_lum=max_lum(e))
    return not problems


def generate(e, attempts=3):
    dest = path_for(e)
    tmp = os.path.join(OUT, "..", ".tmp_" + e["file"].replace(" ", "_"))
    graph = comfy.anima(prompt_for(e), NEG_BG, W, H, e["seed"],
                        steps=STEPS, cfg=CFG, turbo=False,
                        prefix="vn/fw/" + os.path.splitext(e["file"])[0].replace(" ", "_"))
    for i in range(attempts):
        t0 = time.time()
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
            dt = generate(e)
            print("      done in %.0fs" % dt, flush=True)
        p = path_for(e)
        if not os.path.exists(p):
            continue
        r, problems = qa.check_bg(p, max_mean_lum=max_lum(e))
        print("      %-34s lum=%.3f p95=%.3f dark=%.2f sat=%.3f %s"
              % (e["file"], r["mean_lum"], r["p95_lum"], r["dark_fraction"], r["mean_sat"],
                 "OK" if not problems else "FAIL " + "; ".join(problems)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
