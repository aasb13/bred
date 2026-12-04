#!/usr/bin/env python3
"""Generate the 10 backgrounds and 4 CGs of «Нож» into game/images/yan/.

    python3 art/tools/gen_yan_bg.py              # everything missing
    python3 art/tools/gen_yan_bg.py izba         # only files whose name matches
    python3 art/tools/gen_yan_bg.py --report     # the log as a table, generate nothing

Recipe (art/style.md §5.5, the series' own): Anima-Aesthetic v1.0 at Q5_K_M through
UnetLoaderGGUF, no turbo LoRA, 30 steps, CFG 4.0, euler/simple. Rendered at 1280x720 —
a 16:9 size inside the model's native range — and Lanczos'd up to the 1920x1080 the
engine expects. 1920x1080 natively is outside what the model was trained for and costs
254 s a frame on this card; 1280x720 is a quarter of that. Backgrounds are scenery and carry no people at all —
the positive prompt says so and the negative names every human noun.

A file that already exists is skipped by existence alone (AGENTS.md §2.6): no
retry loop, no numbers deciding anything, nothing deleted.
"""
import json
import os
import sys
import time

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "game", "images", "yan")
RAW = os.path.join(ROOT, "art", "raw", "yan")
LOG = os.path.join(RAW, "generation_log_bg.json")
sys.path.insert(0, HERE)

import comfy  # noqa: E402

STYLE_BG = ("masterpiece, best quality, safe, anime illustration, clean lineart, soft cel "
            "shading, muted warm palette, 2010s tv anime background art, @shinkai makoto")

# A background is scenery: no people, ever. SDXL fills an empty room with somebody if the
# negative is polite about it, so every human noun is named and the positive says "empty".
NEG_BG = ("worst quality, low quality, blurry, jpeg artifacts, chromatic aberration, text, "
          "watermark, signature, border, frame, modern objects, electric light, plastic, "
          "sci-fi, people, person, human, human figure, 1boy, 1girl, man, woman, child, "
          "crowd, character, portrait, face, silhouette, silhouette of a person, nude, "
          "naked, skin, body, hands, arms, back view of a person")

NEG_CG = ("worst quality, low quality, blurry, jpeg artifacts, chromatic aberration, text, "
          "watermark, signature, border, frame, modern objects, gore, blood splatter")

STEPS, CFG, W, H = 30, 4.0, 1280, 720
FINAL_W, FINAL_H = 1920, 1080
ATTEMPTS = 1

STOVE = ("a big whitewashed clay stove in the corner, a rough dark wooden table, a long bench "
         "with a folded grey wool blanket, dark wooden ceiling beams, a clay jar on a shelf")

ENTRIES = [
    dict(file="bg yan izba.png", seed=440101,
         subject=("a medieval eastern european peasant izba interior, " + STOVE + ", a clay bowl "
                  "and a wooden spoon on the table, a small window with a closed wooden shutter, "
                  "a bunch of dried herbs hanging from a beam, a coarse linen shirt drying by "
                  "the stove"),
         light=("grey daylight through the small window, flat and cold, one dull ember glow "
                "from the stove mouth"),
         tail=("the room is poor and swept clean, wood and clay and nothing else, "
               "empty room, no people in the frame")),
    dict(file="bg yan izba night.png", seed=440102,
         subject=("the same empty peasant izba at night, " + STOVE + ", the shutter closed, an "
                  "oil lamp on the table burning very low, a folded wool blanket left on the "
                  "bench, everything still and nobody in the room"),
         light=("one dying candle flame as the only light, deep shadows thrown from the stove "
                "up to the ceiling"),
         tail=("the room is nearly black, the bench and the lamp the only readable shapes, "
               "empty room, no people in the frame")),
    dict(file="bg yan yard.png", seed=440116,
         subject=("the empty muddy yard of a poor peasant house in a bohemian village, a low "
                  "wattle fence with a gap where the gate hangs, three hens pecking in the wet "
                  "ground, a stack of split firewood against a low wooden cottage wall, a "
                  "rutted dirt road beyond the fence, a bare tree, puddles between the stones"),
         light=("flat grey morning light under a wet sky, no sun, the mud and the wood the only "
                "warm tones"),
         tail=("an empty yard nobody is standing in, no people in the frame")),
    dict(file="bg yan yard night.png", seed=440116,
         subject=("the empty muddy yard of a poor peasant house in a bohemian village, a low "
                  "wattle fence with a gap where the gate hangs, three hens pecking in the wet "
                  "ground, a stack of split firewood against a low wooden cottage wall, a "
                  "rutted dirt road beyond the fence, a bare tree, puddles between the stones"),
         light=("the same yard at night, cold blue moonlight from above and one thin warm seam "
                "of light under the shut of the small window"),
         tail=("an empty dark yard, no people in the frame")),
    dict(file="bg yan tavern.png", seed=440103,
         subject=("a village tavern interior in the evening, low ceiling with dark beams, long "
                  "rough tables and benches, tallow candles in clay saucers, a wooden counter "
                  "with a barrel behind it, a stone hearth with an iron cauldron hanging over "
                  "the fire, clay mugs and a wet rag on the counter, a shelf of mismatched "
                  "pottery, bunches of onions hanging from a beam"),
         light=("warm yellow light from the hearth and the tallow candles, smoke in the air, "
                "the ceiling and the far corners in shadow"),
         tail=("the room is warm, full of smoke, owned and lived in, empty room, no people "
               "in the frame")),
    dict(file="bg yan road.png", seed=440104,
         subject=("a narrow forest road in a wet autumn, dark spruce trees crowding both sides, "
                  "deep muddy wheel ruts, a fallen birch trunk at the edge of the road, grey "
                  "overcast sky visible through the branches"),
         light=("flat overcast daylight, no sun, no shadows, the sky a pale grey strip"),
         tail=("everything is wet and grey-green, the road goes into the forest and the forest "
               "closes over it, empty road, no people in the frame")),
    dict(file="bg yan camp.png", seed=440105,
         subject=("a bandit camp in a forest thicket, two patched canvas tents, a campfire with "
                  "an iron spit and a hanging pot, tree stumps used as seats, a saddle on the "
                  "ground, axes and a coil of rope by a tent, smoke rising into pine branches"),
         light=("daylight filtered through the branches, the fire adding a small orange glow"),
         tail=("the camp is poor and trampled, mud and pine needles everywhere, smoke hanging "
               "between the tree trunks, nobody in the camp, no people in the frame")),
    dict(file="bg yan camp night.png", seed=440106,
         subject=("the same bandit camp at night in heavy rain, two sagging wet tents, the "
                  "campfire drowned and hissing, wet black ashes and steam, puddles in the "
                  "churned mud, dark tree trunks"),
         light=("almost no light at all, only the dull red glow of drowned embers and a faint "
                "cold sheen on the wet canvas"),
         tail=("the frame is dark blue and black, rain falling as streaks, empty camp, no "
               "people in the frame")),
    dict(file="bg yan thicket.png", seed=440107,
         subject=("a narrow clearing in dense undergrowth, ferns and wet grass, twisted bushes, "
                  "a shallow stream at the edge, no path, branches closing the frame on every "
                  "side"),
         light=("a narrow grey opening of sky between the branches, most of the frame in "
                "green shadow"),
         tail=("the place is choked with green and wet, no horizon, no way out of the frame, "
               "empty clearing, no people in the frame")),
    dict(file="bg yan village.png", seed=440108,
         subject=("a village under the wall of a stone castle, the grey stone wall and two "
                  "square towers rising above the roofs, wooden houses with turf roofs, a cart "
                  "stuck in the mud, puddles, an open wooden gate in the wall, smoke from "
                  "chimneys"),
         light=("overcast afternoon, flat grey light, no sun"),
         tail=("the castle wall fills the upper half of the frame and the village sits small "
               "under it, empty street, no people in the frame")),
    dict(file="bg yan gate.png", seed=440114,
         subject=("a village checkpoint at the end of a wooden bridge over a shallow river, "
                  "a rough palisade of pointed logs with an open gate, a small guard hut of "
                  "planks and thatch beside the gate, a striped barrier pole and a wooden "
                  "bench, a lantern on a post, the grey stone castle wall and two towers in "
                  "the distance behind the village roofs, willow trees on the far bank"),
         light=("late summer evening, the sun already down, cold blue dusk with one lantern "
                "burning yellow at the gate"),
         tail=("the bridge planks are worn and wet, the water below is dark, the post is empty "
               "and the gate stands open, no people in the frame")),
    dict(file="bg yan inn.png", seed=440109,
         subject=("a village inn interior, a wooden counter with a barrel and a row of clay "
                  "mugs, shelves of pottery, a long table with benches, a wooden staircase "
                  "going up, an iron cauldron in the hearth, clean rushes on the floor"),
         light=("warm firelight from the hearth, the staircase and the upper part of the room "
                "in half shadow"),
         tail=("the room is clean and warm and smells of food, brighter than the izba, empty "
               "room, no people in the frame")),
    dict(file="bg yan loft.png", seed=440110,
         subject=("an attic room above an inn, three simple wooden beds with straw mattresses "
                  "and grey wool blankets, a low sloped ceiling with heavy beams, a narrow "
                  "window in the wall, a small oil lamp on the windowsill, a wooden chest, "
                  "folded linen on the end of one bed"),
         light=("one small lamp as the only light, warm and close, the far corner of the attic "
                "in soft darkness"),
         tail=("the room is clean and quiet, the blankets smooth, empty room, no people in "
               "the frame")),
    dict(file="bg yan square.png", seed=440112,
         subject=("a wide market square of a medieval town in summer, grey cobblestones worn "
                  "smooth in the middle, rows of wooden stalls with patched cloth awnings, "
                  "barrels and crates, bunches of onions and strings of dried fish hanging "
                  "from the beams, a low stone well in the middle of the square, tall gabled "
                  "houses with plastered walls on all four sides, and over the roofs the grey "
                  "wall and two square towers of a castle"),
         light=("bright hazy summer daylight, strong sun on the cobbles, short hard shadows "
                "under the awnings"),
         tail=("the square is full of goods and nobody is in frame, stalls and barrels and "
               "shadows only, empty square, no people in the frame")),
    dict(file="bg yan shop.png", seed=440113,
         subject=("the interior of a cloth merchant's shop, wooden shelves stacked with bolts "
                  "of wool and linen cloth in dull reds, blues and undyed grey, a long counter "
                  "with a brass balance and a set of iron weights, an open ledger book and a "
                  "quill beside it, a box of ribbon rolls, a dark doorway to a back room, a "
                  "swept wooden floor"),
         light=("daylight through a small window and the open door, dust hanging in the air, "
                "the back of the shop and the doorway in shadow"),
         tail=("the shop is narrow and well kept, shelves to the ceiling, empty shop, no people "
               "in the frame")),
    dict(file="cg yan knife.png", seed=440111,
         subject=("a dark peasant izba at night seen from behind a standing figure, the figure "
                  "in a grey linen tunic with a short kitchen knife raised in one hand, an "
                  "older woman asleep on top of the clay stove under a wool blanket, her face "
                  "turned to the wall, one dying candle on the table, no blood"),
         light=("a single dying candle, warm on the raised hand and the blanket, the rest of "
                "the room almost black"),
         tail=("the composition is still and quiet, the knife is small and ordinary, the "
               "horror is in how calm the frame is"),
         neg=NEG_CG),
    dict(file="cg yan camp.png", seed=440112,
         subject=("a bandit camp at night in heavy rain, dark shapes lying between two sagging "
                  "tents, one figure standing among them holding a short dagger at his side, a "
                  "drowned campfire glowing red, rain falling as bright streaks through the "
                  "embers' light, faces not visible"),
         light=("the only light is the red glow of the drowned fire, everything else black and "
                "wet"),
         tail=("the frame is dark, cold and quiet, the standing figure is the only vertical "
               "thing in it"),
         neg=NEG_CG),
    dict(file="cg yan ijik.png", seed=440113,
         subject=("a close shot inside a dark tent at night, a young man asleep on his side "
                  "with his knees drawn up: broad shoulders, shaggy brown hair, a thin pale scar "
                  "through one eyebrow, stubble, a brown leather vest over a grey shirt, his "
                  "face peaceful and turned towards the light; over him, kneeling and seen from "
                  "behind so his own face is not visible, a second young man in a grey linen "
                  "tunic holding a short dagger near the sleeper's throat, one hand in the "
                  "sleeper's hair"),
         light=("dim red ember light from an opening in the tent, the sleeping face the "
                "brightest thing in the frame"),
         tail=("the moment is held, nothing is happening yet, the blade is close and the hand "
               "is not moving"),
         neg=NEG_CG),
    dict(file="cg yan bread.png", seed=440114,
         subject=("a close shot of a warm inn table, an iron pot of hot porridge with butter "
                  "melting in it, a thick slice of white bread beside it, a wooden spoon, two "
                  "hands resting on the wood, steam rising"),
         light=("warm firelight from the side, the steam catching the light, the background "
                "soft and dark"),
         tail=("the frame is warm, close and abundant, the hands are still and clean"),
         neg=NEG_CG),
]


def path_for(e):
    return os.path.join(OUT, e["file"])


def slug(e):
    return os.path.splitext(e["file"])[0].replace(" ", "_")


def prompt_for(e):
    return ", ".join([STYLE_BG, e["subject"], e["light"], e["tail"]])


def load_log():
    try:
        with open(LOG) as f:
            return json.load(f)
    except (FileNotFoundError, ValueError):
        return {}


def save_log(log):
    os.makedirs(RAW, exist_ok=True)
    with open(LOG, "w") as f:
        json.dump(log, f, indent=1, sort_keys=True, ensure_ascii=False)


def finish(raw_path, dest):
    """Lanczos the 1280x720 render up to the 1920x1080 the engine expects."""
    im = Image.open(raw_path).convert("RGB")
    if im.size != (FINAL_W, FINAL_H):
        im = im.resize((FINAL_W, FINAL_H), Image.LANCZOS)
    tmp = dest + ".part"
    im.save(tmp, "PNG")
    os.replace(tmp, dest)


def render(e, seed):
    plate = os.path.join(RAW, slug(e) + ".png")
    graph = comfy.anima(prompt_for(e), e.get("neg", NEG_BG), W, H, seed,
                        steps=STEPS, cfg=CFG, turbo=False, prefix="vn/yan/" + slug(e))
    t0 = time.time()
    comfy.run(graph, plate, timeout=1800)
    finish(plate, path_for(e))
    return time.time() - t0


def main(argv):
    report_only = "--report" in argv
    force = "--force" in argv
    argv = [a for a in argv if not a.startswith("--")]
    todo = [e for e in ENTRIES if not argv or any(a in e["file"] for a in argv)]
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(RAW, exist_ok=True)
    log = load_log()

    if report_only:
        for e in todo:
            row = log.get(e["file"])
            if not row:
                print("%-24s %s" % (e["file"], "not generated"))
            else:
                print("%-24s seed %-7d %6.0fs %s" % (e["file"], row["seed"], row["render_s"],
                                                     "ok" if row["ok"] else "?"))
        return 0

    for e in todo:
        if os.path.exists(path_for(e)) and not force:
            print("skip (exists): %s" % e["file"], flush=True)
            continue
        for attempt in range(1, ATTEMPTS + 1):
            seed = e["seed"] + attempt - 1
            print("gen seed %d: %s" % (seed, e["file"]), flush=True)
            elapsed = render(e, seed)
            log[e["file"]] = {"file": e["file"], "seed": seed, "attempt": attempt,
                              "render_s": round(elapsed, 1), "ok": True,
                              "prompt": prompt_for(e)}
            save_log(log)
            print("  %.0fs" % elapsed, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
