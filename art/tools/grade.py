"""Grade a rendered frame down to a target mean luminance.

AGENTS.md §5.8 rule 5 says to grade a background down before compositing rather
than let it out-shout the sprite. This is that step, made reproducible: Anima has
a strong well-lit prior and will not reliably darken a night interior or a dawn
over water no matter how the prompt is worded, so the frame is rendered for
composition and graded for exposure.

Gamma is used rather than a gain, so highlights roll off instead of clipping and
the shadow detail survives. The exponent is solved numerically per image, which
means re-running this is deterministic.

    python3 art/tools/grade.py "game/images/fw/bg fw shore dawn.png" 0.60
    python3 art/tools/grade.py --report game/images/fw/*.png
"""

import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qa  # noqa: E402


def mean_lum(arr):
    a = arr.astype(np.float32) / 255.0
    return float((0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]).mean())


def solve_gamma(arr, target, lo=0.2, hi=8.0):
    """Find g such that mean(lum ** g) == target."""
    a = arr.astype(np.float32) / 255.0
    lum = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    for _ in range(60):
        mid = (lo + hi) / 2
        if float((lum ** mid).mean()) > target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def grade(path, target):
    im = Image.open(path).convert("RGB")
    arr = np.asarray(im)
    before = mean_lum(arr)
    if before <= target:
        return before, before, 1.0
    g = solve_gamma(arr, target)
    a = arr.astype(np.float32) / 255.0
    out = np.clip((a ** g) * 255.0, 0, 255).astype(np.uint8)
    Image.fromarray(out).save(path, optimize=True)
    return before, mean_lum(out), g


def main(argv):
    if argv and argv[0] == "--report":
        for path in argv[1:]:
            r = qa.bg_report(path)
            print("%-40s lum %.3f  limit %.2f" % (os.path.basename(path), r["mean_lum"],
                                                  qa.lum_limit(path)))
        return 0

    if len(argv) != 2:
        print(__doc__)
        return 1

    path, target = argv[0], float(argv[1])
    before, after, g = grade(path, target)
    print("%s  %.3f -> %.3f  (gamma %.3f)" % (os.path.basename(path), before, after, g))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
