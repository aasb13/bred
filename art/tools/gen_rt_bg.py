#!/usr/bin/env python3
"""Generate the 9 backgrounds and 3 CGs of «Рацион» into game/images/ration/.

    python3 art/tools/gen_rt_bg.py              # everything missing or failing
    python3 art/tools/gen_rt_bg.py corridor     # only files whose name matches
    python3 art/tools/gen_rt_bg.py --report      # the log as a table, generate nothing

Recipe (art/style.md): Anima-Aesthetic, no turbo LoRA, 30 steps, CFG 4.0, euler/simple,
1920x1080. One job at a time — the ComfyUI queue is shared with a second artist.

A frame that misses its own luminance ceiling is re-rendered at seed + 1, three attempts
at most. Entries that share a seed (bridge and aft are one ship) are rendered as a group,
so when the group moves to the next seed it moves whole.

The log lands in art/raw/rt/generation_log_bg.json and is rewritten after every frame.
"""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "game", "images", "ration")
LOG = os.path.join(ROOT, "art", "raw", "rt", "generation_log_bg.json")
sys.path.insert(0, HERE)

import comfy  # noqa: E402
import qa  # noqa: E402
## Правило серии (AGENTS.md §2.6): одна генерация — один кадр. Никаких
## автоматических повторов и никаких решений по числам qa/PIL: числа не заменяют
## глаза. Файл, который уже лежит на диске, не перерисовывается и не удаляется —
## переделку заказывает человек, глядя на картинку.


STYLE_BG = ("masterpiece, best quality, safe, anime illustration, clean lineart, soft cel "
            "shading, muted warm palette, 2010s tv anime background art, @shinkai makoto")

# art/style.md's NEG_BG already carries text, watermark, border and frame; they are not
# repeated here because a duplicated token only dilutes the weight of the one that counts.
NEG_BG = ("worst quality, low quality, artist name, blurry, jpeg artifacts, chromatic "
          "aberration, text, watermark, signature, border, frame, people in foreground")

# cg rt bunk is the one frame built around two bodies, so it keeps every other term but
# must not forbid them.
NEG_CG_PEOPLE = ("worst quality, low quality, artist name, blurry, jpeg artifacts, chromatic "
                 "aberration, text, watermark, signature, border, frame")

STEPS, CFG, W, H = 30, 4.0, 1920, 1080
ATTEMPTS = 1

# ------------------------------------------------------------------ fragments
# The ship's interiors share one geometry: grey painted metal, pipes and ducting along the
# walls, seams taped over, a warm yellow bulb — so corridor, galley, bunk and hold read as
# the same vessel. The void stays near-black with few stars, never postcard space.
SHIP = ("grey painted metal panels, rivets, thick pipes and ducting along the walls, seams "
        "patched with grey duct tape, scuffed plastic, worn handrails")

ENTRIES = [
    dict(file="bg rt dock.png", seed=420101, ceiling=0.50,
         subject="a freight dock at dawn on a cold frontier station, cracked concrete apron, "
                 "long stacks of grey shipping crates, an old flatbed truck parked at the "
                 "berth, two loading cranes overhead, the dark hull of a small hauler filling "
                 "the left edge of the frame",
         light="dawn, cold pale blue-grey sky, flat early light without sun, thin long shadows "
               "on the concrete",
         tail="the sky is the only bright thing, the dock is cool and grey, work lamps still "
              "burning over the crates"),
    dict(file="bg rt bridge.png", seed=420102, ceiling=0.36,
         subject="the cramped cockpit of a small cargo hauler, two worn padded seats, a low "
                 "console of scratched buttons and toggle switches, a wide viewport looking "
                 "out into darkness, a tin mug screwed to the panel, cables taped along the "
                 "window frame, " + SHIP,
         light="warm yellow light from a single overhead bulb and the dim green glow of the "
               "console, outside the viewport almost black with a few faint stars",
         tail="the cabin is small and warm, every surface grey and dented, the darkness outside "
              "reads as a wall"),
    dict(file="bg rt corridor.png", seed=420103, ceiling=0.32,
         subject="a narrow corridor inside a small cargo ship, walls barely wide enough for one "
                 "person, a single yellow lamp on the ceiling, a steel ladder at the far end, "
                 "scuffed deck plates, " + SHIP,
         light="one warm yellow bulb on the ceiling making a small pool of light on the deck "
               "below it, the rest of the corridor dark grey",
         tail="everything is dented and repaired by hand, the far end of the corridor is not "
              "lit at all, deep shadow closing the shot"),
    dict(file="bg rt galley.png", seed=420104, ceiling=0.40,
         subject="the little mess room of a cargo ship, a narrow table with plates screwed down "
                 "to it, a two-burner stove, a shelf of mismatched mugs, a bench seat, a kettle "
                 "steaming on the stove, " + SHIP,
         light="a warm lamp hanging low over the table, warm yellow light, the corners of the "
               "room in soft shadow",
         tail="the room is small and lived in, warm and quiet, grey metal softened by wood and "
              "cloth"),
    dict(file="bg rt bunk.png", seed=420105, ceiling=0.30,
         subject="a cramped two-person cabin on a cargo ship, two stacked bunk beds with thin "
                 "mattresses, a thin curtain half drawn, a small night light on the wall, boots "
                 "left on the deck, a hatch in the ceiling, " + SHIP,
         light="one small warm night light on the wall beside the upper bunk, everything else "
               "in the cabin dark",
         tail="the cabin is tiny and warm, only the bunks and the deck near the light are "
              "visible, the corners are black"),
    dict(file="bg rt hold.png", seed=420106, ceiling=0.38,
         subject="the cargo hold of a small hauler, tall stacks of grey ration crates lashed "
                 "with ratchet straps, a narrow aisle between the stacks, the ribs of the hull "
                 "showing on the walls, a steel hatch in the deck, " + SHIP,
         light="a single cold white work lamp high above the aisle, a narrow hard light on "
               "the nearest crates, the stacks behind it in shadow",
         tail="most of the hold is unlit, the aisle reads as a channel of pale light through "
              "darkness, the crates endless and identical"),
    dict(file="bg rt lane.png", seed=420107, ceiling=0.16,
         subject="the view from the cockpit of a small cargo ship in flight, the dark void "
                 "ahead, a sparse scattering of faint stars, a distant hazy band of pale glow "
                 "where the lane runs, the edge of the ship's hull and window frame in the "
                 "foreground",
         light="almost total darkness, only the faint glow of the lane and a dim reflection on "
               "the window glass",
         tail="space is black and empty, the stars few and cold, nothing cheerful in the view"),
    dict(file="bg rt wreck.png", seed=420108, ceiling=0.22,
         subject="a small cargo ship broken in two in the void, the bow intact and dark, the "
                 "stern half burning with a bright orange fire along its torn edge, the fire "
                 "lighting the ripped hull plates, debris drifting between the halves, the ship "
                 "filling a third of the frame",
         light="the fire is the only strong light in an almost black frame, hot orange against "
               "black space, a handful of faint stars",
         tail="the two halves drift apart slowly, the fire reads clearly and the rest of the "
              "frame is dark"),
    dict(file="bg rt aft.png", seed=420102, ceiling=0.25,
         subject="the interior of the torn-off stern half of a cargo ship, a dark compartment "
                 "with ripped cables hanging from the ceiling, torn bulkheads open to space, "
                 "sparks falling from a broken panel, scattered crates and a buckled hatch, "
                 + SHIP,
         light="one failing cold blue-white strip lamp far at the end, the near half of the "
               "compartment almost black, sparks throwing small orange flashes",
         tail="the compartment is dark and cold, the lamp light stops a few metres in and the "
              "rest of the frame is shadow"),
    dict(file="cg rt impact.png", seed=420109, ceiling=0.55,
         subject="the moment a torpedo strikes the hull of a small cargo ship, a blinding flash "
                 "at the hull, the plating tearing open, metal fragments and debris flying "
                 "across the frame, hard white light washing over the ship's surface, no face "
                 "visible in the light",
         light="an intense white flash as the only light, everything else falling away into "
               "black",
         tail="the frame is dominated by the flash and the flying debris, the rest is darkness"),
    dict(file="cg rt halves.png", seed=420110, ceiling=0.20,
         subject="two halves of a broken cargo ship separated by empty space, fire pouring "
                 "out of the stern's torn edge and lighting its own hull plates, the bow dark "
                 "and intact, a wide shot from outside the ship, the void all around",
         light="the fire is the only real light, orange on the stern and its drifting debris, "
               "the bow lit faintly by its own running lamps, a few stars",
         tail="wide and cold, the ship small in the frame, the black space swallowing "
              "everything else"),
    dict(file="cg rt bunk.png", seed=420111, ceiling=0.22,
         subject="two people lying close together in a ship's bunk in the half dark, a small "
                 "warm night light on the wall, their shoulders and arms bare above a thin "
                 "blanket, faces turned away from the light, silhouettes outlined by the lamp, "
                 "close and still, nothing explicit",
         light="a single small warm night light, the cabin beyond it almost black",
         tail="the frame is quiet and intimate, warm on the two bodies and dark everywhere else",
         neg=NEG_CG_PEOPLE),
]


# ------------------------------------------------------------------ plumbing

def path_for(e):
    return os.path.join(OUT, e["file"])


def slug(e):
    return os.path.splitext(e["file"])[0].replace(" ", "_")


def neg_for(e):
    return e.get("neg", NEG_BG)


def prompt_for(e):
    return ", ".join([STYLE_BG, e["subject"], e["light"], e["tail"]])


def seed_groups(entries):
    """Entries sharing a seed are rendered together, in first-appearance order."""
    by_seed = {}
    for e in entries:
        by_seed.setdefault(e["seed"], []).append(e)
    order, seen = [], set()
    for e in entries:
        if e["seed"] not in seen:
            seen.add(e["seed"])
            order.append(by_seed[e["seed"]])
    return order


def measure(e):
    r, problems = qa.check_bg(path_for(e), max_mean_lum=e["ceiling"])
    return r, problems


def passes(e):
    ## Существование, и только оно: числа qa больше ничего не решают (§2.6).
    return os.path.exists(path_for(e))


def render(e, seed):
    tmp = path_for(e) + ".part"
    prefix = "vn/rt/" + slug(e)
    graph = comfy.anima(prompt_for(e), neg_for(e), W, H, seed,
                        steps=STEPS, cfg=CFG, turbo=False, prefix=prefix)
    t0 = time.time()
    comfy.run(graph, tmp, timeout=1800)
    os.replace(tmp, path_for(e))
    return time.time() - t0


def load_log():
    try:
        with open(LOG) as f:
            return json.load(f)
    except (FileNotFoundError, ValueError):
        return {}


def save_log(log):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "w") as f:
        json.dump(log, f, indent=1, sort_keys=True, ensure_ascii=False)


def record(log, e, seed, attempt, elapsed):
    r, problems = measure(e)
    log[e["file"]] = {
        "file": e["file"],
        "seed": seed,
        "attempt": attempt,
        "render_s": round(elapsed, 1),
        "ceiling": e["ceiling"],
        "size": list(r["size"]),
        "mean_lum": round(r["mean_lum"], 4),
        "p95_lum": round(r["p95_lum"], 4),
        "dark_fraction": round(r["dark_fraction"], 4),
        "mean_sat": round(r["mean_sat"], 4),
        "problems": problems,
        "status": "ok" if not problems else "fail",
        "prompt": prompt_for(e),
    }
    return not problems


def main(argv):
    report_only = "--report" in argv
    force = "--force" in argv
    argv = [a for a in argv if not a.startswith("--")]
    todo = [e for e in ENTRIES if not argv or any(a in e["file"] for a in argv)]
    os.makedirs(OUT, exist_ok=True)
    log = load_log()

    if report_only:
        for e in todo:
            row = log.get(e["file"])
            if not row:
                print("%-22s %8s %8s %8s  %s" % (e["file"], "-", "-", "-", "not generated"))
                continue
            print("%-22s %8d %8d %8.3f  %s" % (e["file"], row["seed"], row["attempt"],
                                               row["mean_lum"], row["status"]))
        return 0

    for group in seed_groups(todo):
        base = group[0]["seed"]
        shared = len(group) > 1

        if not force and all(passes(e) for e in group):
            for e in group:
                print("skip (exists, passes): %s" % e["file"], flush=True)
                record(log, e, log.get(e["file"], {}).get("seed", base), 0, 0.0)
            save_log(log)
            continue

        for attempt in range(1, ATTEMPTS + 1):
            seed = base + attempt - 1
            pending = [e for e in group if shared or not passes(e)]
            if not pending:
                break
            for e in pending:
                print("gen seed %d: %s" % (seed, e["file"]), flush=True)
                elapsed = render(e, seed)
                ok = record(log, e, seed, attempt, elapsed)
                save_log(log)
                r = log[e["file"]]
                print("  %.0fs lum=%.3f p95=%.3f dark=%.2f  %s"
                      % (elapsed, r["mean_lum"], r["p95_lum"], r["dark_fraction"],
                         "OK" if ok else "FAIL " + "; ".join(r["problems"])), flush=True)
            if all(not log[e["file"]]["problems"] for e in group):
                break
        else:
            for e in group:
                if log.get(e["file"], {}).get("status") != "ok":
                    print("UNRESOLVED after %d attempts: %s" % (ATTEMPTS, e["file"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
