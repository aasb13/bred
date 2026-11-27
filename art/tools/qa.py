"""Numeric QA for generated art.

No agent in this environment can see an image, so every asset is checked by
measurement instead. These are not aesthetic judgements — they catch the failure
modes that actually happen: wrong canvas, opaque "transparent" sprites, a plate
that keyed badly, two figures instead of one, a background that came out too
bright for a story set in the dark.

    python3 art/tools/qa.py game/images/fw/*.png
"""

# ВНИМАНИЕ (AGENTS.md §2.6 и §5.10): это измерительный прибор, а не привратник.
# Ни один генератор не имеет права перерисовывать или удалять картинку из-за
# того, что здесь получилось число вне порога: пороги писались вслепую, а кадр
# видит только человек. Печатать отчёт — да; ветвиться по нему — нет.


import sys

import numpy as np
from PIL import Image
from scipy import ndimage


def _load(path):
    im = Image.open(path)
    return im


def bg_report(path):
    im = _load(path).convert("RGB")
    a = np.asarray(im).astype(np.float32) / 255.0
    lum = (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2])
    mx, mn = a.max(axis=2), a.min(axis=2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    return {
        "size": im.size,
        "mean_lum": float(lum.mean()),
        "p95_lum": float(np.percentile(lum, 95)),
        "dark_fraction": float((lum < 0.10).mean()),
        "mean_sat": float(sat.mean()),
    }


## Expected mean luminance ceiling per asset. The novel runs from a lantern-lit dusk to a
## black tunnel to a sunrise, so one global number is wrong: a "festival dusk" forced under
## 0.30 stops being dusk, and a horror CG allowed at 0.42 stops being horror.
LUM_MAX = {
    # Chapter one, the festival: the only bright part of the story, and it is
    # supposed to look like a warm summer evening.
    "bg fw festival dusk": 0.50,
    "bg fw festival night": 0.46,
    "bg fw festival panic": 0.38,
    "bg fw fireworks sky": 0.42,     # a sky full of fireworks is bright by nature
    "bg fw title": 0.50,
    "bg fw konbini lit": 0.55,       # fluorescent interior, lights deliberately on
    # Everything from the moment the lights go out until the tunnel.
    "bg fw konbini dark": 0.20,
    "bg fw street dark": 0.25,
    "bg fw station night": 0.25,
    "bg fw platform night": 0.25,
    "bg fw school night": 0.25,
    "bg fw school corridor": 0.30,
    "bg fw gym": 0.28,
    "bg fw tunnel": 0.25,
    "bg fw tunnel deep": 0.22,
    # Chapter six, dawn over water: genuinely bright, but it must stay pale,
    # not blown out.
    "bg fw port dawn": 0.78,
    "bg fw shore dawn": 0.62,
    # CGs.
    "cg fw fireworks crowd": 0.58,
    "cg fw bite": 0.15,
    "cg fw tunnel dark": 0.25,
    "cg fw gym door": 0.20,
    "cg fw port farewell": 0.70,
    "cg fw mio flashlight": 0.62,
}
LUM_MAX_DEFAULT = 0.30


def lum_limit(path):
    stem = path.rsplit("/", 1)[-1].rsplit(".", 1)[0]
    return LUM_MAX.get(stem, LUM_MAX_DEFAULT)


def check_bg(path, max_mean_lum=None, min_mean_lum=0.02):
    if max_mean_lum is None:
        max_mean_lum = lum_limit(path)
    r = bg_report(path)
    problems = []
    if r["size"] != (1920, 1080):
        problems.append("size %s, expected (1920, 1080)" % (r["size"],))
    if r["mean_lum"] > max_mean_lum:
        problems.append("mean luminance %.3f is too bright for a night story (max %.2f)"
                        % (r["mean_lum"], max_mean_lum))
    if r["mean_lum"] < min_mean_lum:
        problems.append("mean luminance %.3f is essentially black — nothing renders" % r["mean_lum"])
    return r, problems


def _components(mask, downsample=4, min_share=0.02):
    """Count only blobs worth worrying about; keying always leaves a few specks."""
    small = mask[::downsample, ::downsample]
    lab, n = ndimage.label(small)
    if n == 0:
        return 0, 0.0
    sizes = ndimage.sum(small, lab, range(1, n + 1))
    total = sizes.sum()
    if not total:
        return 0, 0.0
    real = int((sizes >= total * min_share).sum())
    return real, float(sizes.max() / total)


def sprite_report(path):
    im = _load(path)
    has_alpha = im.mode in ("RGBA", "LA") or "transparency" in im.info
    im = im.convert("RGBA")
    a = np.asarray(im)
    alpha = a[..., 3].astype(np.float32) / 255.0
    rgb = a[..., :3].astype(np.float32)
    mask = alpha > 0.5

    ys, xs = np.where(mask)
    if len(ys) == 0:
        return {"size": im.size, "has_alpha": has_alpha, "coverage": 0.0,
                "empty": True, "corners": [float(alpha[0, 0]), float(alpha[0, -1]),
                                           float(alpha[-1, 0]), float(alpha[-1, -1])]}

    h, w = alpha.shape
    n_comp, biggest = _components(mask)

    # Green/blue despill leftovers: strongly tinted pixels inside the figure.
    r_, g_, b_ = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    green_fringe = ((g_ > r_ + 30) & (g_ > b_ + 30) & mask).sum() / max(mask.sum(), 1)
    blue_fringe = ((b_ > r_ + 30) & (b_ > g_ + 30) & mask).sum() / max(mask.sum(), 1)

    return {
        "size": im.size,
        "has_alpha": has_alpha,
        "coverage": float(mask.mean()),
        "empty": False,
        "bbox": (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())),
        "top_margin": float(ys.min() / h),
        "bottom_margin": float((h - 1 - ys.max()) / h),
        "left_margin": float(xs.min() / w),
        "right_margin": float((w - 1 - xs.max()) / w),
        "components": n_comp,
        "biggest_component": biggest,
        "green_fringe": float(green_fringe),
        "blue_fringe": float(blue_fringe),
        "corners": [float(alpha[0, 0]), float(alpha[0, -1]),
                    float(alpha[-1, 0]), float(alpha[-1, -1])],
        "top_row_fill": float(mask[0].mean()),
    }


def check_sprite(path):
    r = sprite_report(path)
    problems = []
    if r["size"] != (1024, 1536):
        problems.append("size %s, expected (1024, 1536)" % (r["size"],))
    if not r["has_alpha"]:
        problems.append("no alpha channel — the keying step did not run")
    if r.get("empty"):
        problems.append("fully transparent: nothing was keyed in")
        return r, problems
    if any(c > 0.02 for c in r["corners"]):
        problems.append("corners not transparent: %s" % [round(c, 3) for c in r["corners"]])
    if not 0.08 <= r["coverage"] <= 0.60:
        problems.append("figure covers %.1f%% of the frame — expected 8-60%%"
                        % (r["coverage"] * 100))
    if r["components"] > 2:
        problems.append("%d separate blobs — more than one figure, or a bad key"
                        % r["components"])
    if r["biggest_component"] < 0.90:
        problems.append("largest blob is only %.0f%% of the figure — scattered key"
                        % (r["biggest_component"] * 100))
    # A few pixels of hair touching the top edge is fine — the sprite is displayed
    # bottom-aligned at full screen height, so that just means the head sits at the
    # top of the frame. What is not fine is the head being cut *through*: a wide
    # opaque band across row 0.
    if r.get("top_row_fill", 0.0) > 0.03:
        problems.append("%.0f%% of the top row is opaque — the head is cut through by the frame"
                        % (r["top_row_fill"] * 100))
    if r["top_margin"] > 0.18:
        problems.append("top margin %.0f%% — the head is too low for a cowboy shot"
                        % (r["top_margin"] * 100))
    if r["bottom_margin"] > 0.12:
        problems.append("bottom margin %.0f%% — the crop is floating, not cut at the edge"
                        % (r["bottom_margin"] * 100))
    if r["green_fringe"] > 0.02:
        problems.append("green fringe on %.1f%% of the figure" % (r["green_fringe"] * 100))
    if r["blue_fringe"] > 0.02:
        problems.append("blue fringe on %.1f%% of the figure" % (r["blue_fringe"] * 100))
    return r, problems


def main(argv):
    if not argv:
        print(__doc__)
        return 1
    bad = 0
    for path in argv:
        name = path.rsplit("/", 1)[-1]
        if name.startswith(("bg ", "cg ")):
            r, problems = check_bg(path)
        else:
            r, problems = check_sprite(path)
        flag = "FAIL" if problems else "ok  "
        if problems:
            bad += 1
        print("%s %-38s %s" % (flag, name, {k: (round(v, 3) if isinstance(v, float) else v)
                                            for k, v in r.items() if k != "bbox"}))
        for p in problems:
            print("      - " + p)
    print("\n%d/%d assets failed" % (bad, len(argv)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
