#!/usr/bin/env python3
"""Move a novel's dialogue out of the compiled script and into data files.

    python3 art/tools/text_extract.py --story yan
    python3 art/tools/text_extract.py --story yan --check

Every say statement becomes a data lookup that falls back to the same sentence
compiled into the build:

    mother "Отдай."          ->  $ say_line(mother, "yan/prologue:4f2a91c8d0", "Отдай.")

The key is the first ten hex digits of the speaker and the original sentence, so
inserting a line above it does not move the line's key, and a text file can be
edited on the host without touching the build. `game/text/<story>/<chapter>.json`
is regenerated from the script on every run; the `.rpy` rewrite is skipped for
lines that are already lookups.

A line that already has an English translation in `game/tl/english/<story>/`
carries both: `{"ru": "...", "en": "..."}`. The translation is matched by its
original sentence, because the id Ren'Py derived from the say statement stops
existing once the statement becomes a lookup.
"""

import argparse
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STORIES = os.path.join(ROOT, "game", "stories")
TEXTS = os.path.join(ROOT, "game", "text")

SAY = re.compile(r'^(\s*)([A-Za-z_][A-Za-z0-9_]* )?"((?:[^"\\]|\\.)*)"\s*$')
QUOTED = re.compile(r'"((?:[^"\\]|\\.)*)"')
TRANSLATE = re.compile(r'^translate \w+ \w+:\s*$')
LOOKUP = re.compile(r'^\s*\$ say_line\((?P<who>[A-Za-z_][A-Za-z0-9_]*|None), "(?P<key>[^"]+)", "(?P<text>(?:[^"\\]|\\.)*)"\)\s*$')
MENU = re.compile(r'^(\s*)menu:\s*$')


def key_for(who, text):
    material = "%s\x00%s" % (who.strip() or "", text)
    return hashlib.sha1(material.encode("utf-8")).hexdigest()[:10]


def load_translations(story):
    """
    Map every original sentence to its English text, read out of the translate
    blocks: the comment above a translation holds the line it replaces.
    """

    table = {}
    folder = os.path.join(ROOT, "game", "tl", "english", "stories", story)

    if not os.path.isdir(folder):
        return table

    for name in sorted(os.listdir(folder)):
        if not name.endswith(".rpy"):
            continue

        with open(os.path.join(folder, name), encoding="utf-8") as fh:
            lines = fh.read().splitlines()

        source = None

        for line in lines:
            if TRANSLATE.match(line):
                source = None
                continue

            stripped = line.strip()
            if not stripped:
                continue

            if stripped.startswith("#"):
                quotes = QUOTED.findall(stripped)
                if quotes:
                    source = quotes[-1]
                continue

            if source is not None:
                quotes = QUOTED.findall(stripped)
                if quotes:
                    table.setdefault(source, quotes[0])
                source = None

    return table


def convert(path, story, chapter, translations=None):
    """Rewrite one chapter. Returns the text dictionary keyed by lookup key."""

    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()

    translations = translations or {}
    out = []
    block = {}
    pending_menu = None

    ## Screens and init blocks are UI and setup, not dialogue: a `text "..."` inside
    ## one of them is a displayable, and rewriting it would delete the screen.
    skip_files = ("screens", "scope")
    guarded = re.compile(r'^(\s*)(screen|init|translate|style|python|image|transform)\b.*:\s*$')

    if chapter in skip_files:
        for line in lines:
            say = SAY.match(line)
            if say:
                text = say.group(3)
                english = translations.get(text)
                block[key_for((say.group(2) or "").strip(), text)] = (
                    {"ru": text, "en": english} if english else text)
        return lines, block

    depth = None

    for index, line in enumerate(lines):
        guard = guarded.match(line)
        if guard:
            depth = (len(guard.group(1)), index)
            out.append(line)
            continue

        if depth is not None:
            stripped = line.strip()
            indent = len(line) - len(line.lstrip())
            if stripped and indent <= depth[0]:
                depth = None
            else:
                out.append(line)
                continue

        menu = MENU.match(line)
        if menu:
            pending_menu = len(menu.group(1))
            out.append(line)
            continue

        lookup = LOOKUP.match(line)
        if lookup:
            entry = lookup.group("text")
            english = translations.get(entry)
            block[lookup.group("key").partition(":")[2]] = (
                {"ru": entry, "en": english} if english else entry)
            out.append(line)
            continue

        say = SAY.match(line)
        if not say:
            if line.strip():
                pending_menu = None
            out.append(line)
            continue

        if pending_menu is not None and len(say.group(1)) > pending_menu:
            pending_menu = None
            out.append(line)
            continue

        pending_menu = None

        indent, who, text = say.group(1), (say.group(2) or "").strip(), say.group(3)
        key = key_for(who, text)
        english = translations.get(text)
        block[key] = {"ru": text, "en": english} if english else text
        out.append('%s$ say_line(%s, "%s/%s:%s", "%s")' % (
            indent, who or "None", story, chapter, key, text))

    return out, block


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--story", required=True)
    ap.add_argument("--check", action="store_true", help="report without writing")
    args = ap.parse_args(argv)

    source = os.path.join(STORIES, args.story)
    target = os.path.join(TEXTS, args.story)

    if not os.path.isdir(source):
        print("no such story: %s" % args.story)
        return 1

    total = 0
    translations = load_translations(args.story)

    for name in sorted(os.listdir(source)):
        if not name.endswith(".rpy"):
            continue

        chapter = name[:-4]
        path = os.path.join(source, name)
        lines, block = convert(path, args.story, chapter, translations)
        total += len(block)

        try:
            with open(path, encoding="utf-8") as fh:
                before = fh.read().splitlines()
        except OSError:
            before = []

        if before != lines:
            if args.check:
                print("%s: would be rewritten" % name)
            else:
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write("\n".join(lines) + "\n")

        if args.check:
            print("%s: %d lines" % (name, len(block)))
            continue

        os.makedirs(target, exist_ok=True)
        with open(os.path.join(target, chapter + ".json"), "w", encoding="utf-8") as fh:
            json.dump(block, fh, ensure_ascii=False, indent=1, sort_keys=True)
            fh.write("\n")

    print("%s: %d lines of text" % (args.story, total))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
