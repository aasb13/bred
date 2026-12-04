"""Convert the shipped artwork from PNG to WebP.

Ren'Py 8 reads `.webp` through the same images-directory scan as `.png`, and the image *name*
comes from the file name without its extension — so `bg rt dock.png` and `bg rt dock.webp` both
define `bg rt dock`, and no `.rpy` file needs to change. That is the whole reason this conversion
is safe: it trades bytes for nothing else.

    python3 art/tools/to_webp.py --check     # report what would change, touch nothing
    python3 art/tools/to_webp.py             # write the .webp files next to the PNGs
    python3 art/tools/to_webp.py --prune     # delete a PNG once its WebP exists

Sprites carry alpha and are saved with `exact=True`, which keeps the colour under fully
transparent pixels instead of flattening it to white; that matters at keyed edges, where the
matte is a gradient rather than a cut.
"""

import argparse
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IMAGES = os.path.join(ROOT, "game", "images")

QUALITY = 92
METHOD = 6


def targets():
    for base, _dirs, files in os.walk(IMAGES):
        for name in sorted(files):
            if name.lower().endswith(".png"):
                yield os.path.join(base, name)


def convert(path):
    webp = path[:-4] + ".webp"
    if os.path.exists(webp) and os.path.getmtime(webp) >= os.path.getmtime(path):
        return webp, 0
    im = Image.open(path)
    im.save(webp, "WEBP", quality=QUALITY, method=METHOD, exact=True)
    return webp, os.path.getsize(path)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="report sizes, write nothing")
    ap.add_argument("--prune", action="store_true", help="delete PNGs whose WebP exists")
    args = ap.parse_args(argv[1:])

    total_png = total_webp = 0
    count = 0

    for path in targets():
        webp = path[:-4] + ".webp"
        if args.check:
            if not os.path.exists(webp):
                im = Image.open(path)
                tmp = "/tmp/_webp_check.webp"
                im.save(tmp, "WEBP", quality=QUALITY, method=METHOD, exact=True)
                total_png += os.path.getsize(path)
                total_webp += os.path.getsize(tmp)
                os.remove(tmp)
                count += 1
            continue

        webp, before = convert(path)
        if args.prune and os.path.exists(webp):
            os.remove(path)
        elif not os.path.exists(path):
            continue
        total_png += before or 0
        total_webp += os.path.getsize(webp)
        count += 1

    if total_png:
        print("%d files: %.1f MB PNG -> %.1f MB WebP (%.0f%% smaller)"
              % (count, total_png / 1e6, total_webp / 1e6, 100.0 - 100.0 * total_webp / total_png))
    else:
        print("%d files already converted" % count)


if __name__ == "__main__":
    main(sys.argv)
