#!/usr/bin/env python3
"""Send the art and audio to the CDN host as loose files.

    python3 art/tools/push_content.py --version 7
    python3 art/tools/push_content.py --version 7 --dry-run

The host keeps `content/<n>/images/` and `content/<n>/audio/` as plain files and
builds `content/<n>/content.zip` itself, on the first request for it, caching it
beside the tree and rebuilding whenever a file inside is newer (see
`ascdn-app/main.py`). That is why this script never packs an archive: an rsync of
the tree sends only what changed, where a rebuilt 80 MB zip would go up whole.

The version number must match `content` in `game/cdn.json`. Loose files are the
source of truth; `content.json` beside them is the index the host regenerates
from, and the shipped game ignores it.
"""

import argparse
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GAME = os.path.join(ROOT, "game")
SOURCES = ("images", "audio")


def collect():
    files = []
    for source in SOURCES:
        base = os.path.join(GAME, source)
        for folder, _, names in os.walk(base):
            for name in sorted(names):
                if name.endswith((".rpy", ".rpyc", ".rpyb", ".txt")):
                    continue
                full = os.path.join(folder, name)
                files.append(os.path.relpath(full, GAME).replace(os.sep, "/"))
    return sorted(files)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", type=int, default=None,
                    help="content number, defaults to cdn.json")
    ap.add_argument("--host", default="desu@192.168.50.1")
    ap.add_argument("--root", default="/home/desu/srv/ascdn")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    with open(os.path.join(GAME, "cdn.json"), encoding="utf-8") as fh:
        cdn = json.load(fh)
    version = args.version if args.version is not None else int(cdn["content"])

    files = collect()
    index = {"version": version, "files": files}
    index_path = os.path.join("/tmp", "content-%d.json" % version)
    with open(index_path, "w", encoding="utf-8") as fh:
        json.dump(index, fh, ensure_ascii=False, indent=2)

    target = "%s/content/%d" % (args.root, version)
    ## rsync не создаёт вложенные каталоги сам: без этого первый прогон падает
    ## с «mkdir failed: No such file or directory».
    subprocess.run(["ssh", args.host, "mkdir -p %s" % target], check=True)
    for source in SOURCES:
        cmd = ["rsync", "-a", "--delete", "--info=stats2",
               os.path.join(GAME, source) + "/", "%s:%s/%s/" % (args.host, target, source)]
        if args.dry_run:
            cmd.insert(1, "--dry-run")
        print(" ".join(cmd))
        subprocess.run(cmd, check=True)

    cmd = ["scp", "-q", index_path, "%s:%s/content.json" % (args.host, target)]
    if args.dry_run:
        cmd.insert(2, "-o")
        print(" ".join(cmd))
    else:
        subprocess.run(cmd, check=True)

    print("content %d: %d files on %s:%s (архив соберётся на хосте сам)" % (
        version, len(files), args.host, target))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
