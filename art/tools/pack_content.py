"""Build the content archive that the shipped game downloads on first launch.

The desktop and Android builds carry no pictures and no sound: on startup the game
asks the host for `content/<n>/content.zip`, unpacks it into the save directory and
reads from there from then on. This script produces that archive together with the
index the host serves beside it.

    python3 art/tools/pack_content.py --out /tmp/cdn
    python3 art/tools/pack_content.py --out /tmp/cdn --version 2

The number must match `content` in game/cdn.json: a new number is a new archive,
and every install fetches it once.
"""

import argparse
import hashlib
import json
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GAME = os.path.join(ROOT, "game")
SOURCES = ("images", "audio")
EXCLUDE_EXT = (".rpy", ".rpyc", ".rpyb", ".txt")


def collect():
    files = []
    for source in SOURCES:
        base = os.path.join(GAME, source)
        for folder, _, names in os.walk(base):
            for name in sorted(names):
                if name.endswith(EXCLUDE_EXT):
                    continue
                full = os.path.join(folder, name)
                rel = os.path.relpath(full, GAME).replace(os.sep, "/")
                files.append((rel, full))
    files.sort()
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="directory to write content/<n>/ into")
    ap.add_argument("--version", type=int, default=None, help="content number, defaults to cdn.json")
    args = ap.parse_args()

    with open(os.path.join(GAME, "cdn.json"), encoding="utf-8") as fh:
        cdn = json.load(fh)

    version = args.version if args.version is not None else int(cdn["content"])
    target = os.path.join(args.out, "content", str(version))
    os.makedirs(target, exist_ok=True)

    files = collect()
    archive_path = os.path.join(target, "content.zip")

    with zipfile.ZipFile(archive_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for rel, full in files:
            archive.write(full, rel)

    with open(archive_path, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()

    index = {
        "version": version,
        "sha256": digest,
        "bytes": os.path.getsize(archive_path),
        "files": [rel for rel, _ in files],
    }

    with open(os.path.join(target, "content.json"), "w", encoding="utf-8") as fh:
        json.dump(index, fh, ensure_ascii=False, indent=2)

    print("content %d: %d files, %.1f MB -> %s" % (
        version, len(files), index["bytes"] / 1e6, archive_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
