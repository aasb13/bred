#!/usr/bin/env python3
"""Одна картинка из ComfyUI по одному промпту — чтобы быстро посмотреть, что выйдет.

    python3 art/tools/one.py "девушка в дождь на набережной, ночь" --size 1024x1536
    python3 art/tools/one.py "причал на рассвете, ящики" --size 1920x1080 --full
    python3 art/tools/one.py "..." --style none --seed 77 --out /tmp/probe.png

Стиль дописывается сам: --style sprite (по умолчанию для 1024x1536, тег @kantoku),
--style bg (для 1920x1080, тег @shinkai makoto) или --style none.

Рецепты (AGENTS.md §5.5): turbo — 8 шагов при CFG 1 с LoRA, ~8 с на кадр; --full —
30 шагов при CFG 4 без LoRA, ~46 с на кадр 1920x1080. Картинка печатается путём в конце.
"""

import argparse
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import comfy  # noqa: E402

STYLE_SPRITE = ("masterpiece, best quality, safe, anime illustration, clean lineart, soft cel "
                "shading, muted warm palette, 2010s tv anime background art, @kantoku")
STYLE_BG = ("masterpiece, best quality, safe, anime illustration, clean lineart, soft cel "
            "shading, muted warm palette, 2010s tv anime background art, @shinkai makoto")
NEG = ("worst quality, low quality, artist name, blurry, jpeg artifacts, chromatic aberration, "
       "text, watermark, signature, border, frame")


def with_artist(style_block, artist):
    """STYLE_* заканчивается тегом художника; --artist подменяет его целиком."""
    if not artist:
        return style_block
    head, _, _tag = style_block.rpartition(", @")
    return head + ", " + artist.strip()


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt")
    ap.add_argument("--size", default="1024x1536", help="1024x1536 (спрайт) или 1920x1080 (фон)")
    ap.add_argument("--style", default="auto", choices=["auto", "sprite", "bg", "none"])
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--full", action="store_true", help="30 шагов, CFG 4, без LoRA")
    ap.add_argument("--out", default=None, help="куда сохранить (по умолчанию /tmp/probe_<время>.png)")
    ap.add_argument("--prefix", default="vn/probe")
    ap.add_argument("--artist", default=None,
                    help="заменить тег художника серии, например --artist @personalami")
    args = ap.parse_args(argv)

    w, h = (int(x) for x in args.size.lower().split("x"))
    style = args.style
    if style == "auto":
        style = "bg" if w >= 1500 else "sprite"

    parts = []
    if style == "sprite":
        parts.append(with_artist(STYLE_SPRITE, args.artist))
    elif style == "bg":
        parts.append(with_artist(STYLE_BG, args.artist))
    parts.append(args.prompt)
    prompt = ", ".join(parts)

    seed = args.seed if args.seed is not None else int(time.time()) % 100000
    out = args.out or "/tmp/probe_%d.png" % seed

    t0 = time.time()
    print("seed %d, %dx%d, %s" % (seed, w, h, "full" if args.full else "turbo"), flush=True)
    graph = comfy.anima(prompt, NEG, w, h, seed,
                        steps=30 if args.full else 8,
                        cfg=4.0 if args.full else 1.0,
                        turbo=not args.full,
                        prefix=args.prefix)
    comfy.run(graph, out, timeout=1800)
    print("%.0f с -> %s" % (time.time() - t0, out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
