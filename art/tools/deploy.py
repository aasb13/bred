#!/usr/bin/env python3
"""Push everything this project has to the CDN host, in one command.

    python3 art/tools/deploy.py --version 1.16 --content 11
    python3 art/tools/deploy.py --version 1.16 --content 11 --build-web
    python3 art/tools/deploy.py --version 1.16 --dist /tmp/dist-1.16 --apk /tmp/apk

Order matters and is the order the host needs: the loose content tree first, then
the web build, then the desktop archives and the APK, and `updates.json` last — a
client that reads it must never be told about a file that has not landed yet.
The host application (`deploy/ascdn/main.py`) goes up after that and the unit is
restarted, so the handler and the files it serves are never out of step. The restart
needs passwordless sudo for `systemctl restart ascdn`; `--no-server` skips both.

`--content` defaults to the `content` in `game/cdn.json`. Bump it whenever a
picture, a sound or a text file changed: files already in a player's cache are not
re-fetched, so the number is how the client learns that what it holds is old.

Pass `--dry-run` to print every command without running it.
"""

import argparse
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TOOLS = os.path.join(ROOT, "art", "tools")
HOST = "desu@213.138.68.130"
BASE_URL = "https://ascdn.mooo.com"


def run(cmd, dry):
    print(" ".join(cmd))
    if dry:
        return 0
    return subprocess.run(cmd, check=True).returncode


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", required=True, help="release version, e.g. 1.16")
    ap.add_argument("--content", type=int, default=None, help="content number, defaults to cdn.json")
    ap.add_argument("--dist", help="directory with built desktop archives")
    ap.add_argument("--apk", help="directory holding the release APK")
    ap.add_argument("--web", help="directory with a built web release")
    ap.add_argument("--build-web", action="store_true", help="build the web release with the SDK")
    ap.add_argument("--host", default=HOST)
    ap.add_argument("--root", default="/home/desu/srv/ascdn")
    ap.add_argument("--base-url", default=BASE_URL)
    ap.add_argument("--no-server", action="store_true",
                    help="leave the host application and its unit alone")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    with open(os.path.join(ROOT, "game", "cdn.json"), encoding="utf-8") as fh:
        content = args.content if args.content is not None else int(json.load(fh)["content"])

    py = sys.executable

    run([py, os.path.join(TOOLS, "push_content.py"),
         "--version", str(content), "--host", args.host, "--root", args.root], args.dry_run)

    publish = [py, os.path.join(TOOLS, "publish.py"),
               "--version", args.version,
               "--content", str(content),
               "--host", args.host, "--root", args.root, "--base-url", args.base_url]

    if args.dist:
        publish += ["--dist", args.dist]
    if args.apk:
        publish += ["--apk", args.apk]
    if args.web:
        publish += ["--web", args.web]
    if args.build_web:
        publish += ["--build-web"]

    run(publish, args.dry_run)

    if not args.no_server:
        run(["scp", "-q", os.path.join(ROOT, "deploy", "ascdn", "main.py"),
             "%s:/home/desu/srv/ascdn-app/main.py" % args.host], args.dry_run)
        run(["ssh", args.host, "sudo systemctl restart ascdn"], args.dry_run)

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
