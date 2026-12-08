#!/usr/bin/env python3
"""Publish a BRED release to the CDN host and rewrite updates.json.

Copies the desktop archives to dl/, the APK to apk/, the web build to the site
root (leaving content/, dl/, apk/ and updates.json alone), then writes the file
every launched copy of the game reads to learn whether a newer version exists.

    art/tools/publish.py --version 1.1 --dist /tmp/dist-11 --web /tmp/web-11 \
        --apk /tmp/apk-11

`--build-web` builds the web release with the SDK first, so publishing the
browser copy is one command:

    art/tools/publish.py --version 1.1 --build-web

Both the file names and the checksums come from the build output itself, so a
release can only advertise artefacts that are really on the host.
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys

PLATFORMS = {
    "windows": "-win.zip",
    "linux": "-linux.tar.bz2",
    "mac": "-mac.zip",
    "pc": "-pc.zip",
    "market": "-market.zip",
}

WEB_EXCLUDES = ("content/", "dl/", "apk/", "updates.json")


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def rsync(src, dst, host, extra=()):
    cmd = ["rsync", "-a", "--info=stats2", *extra, src, "%s:%s" % (host, dst)]
    subprocess.run(cmd, check=True)


def build_web(version):
    """Run the SDK's web build and return the directory it wrote."""

    sdk = os.environ.get("RENPY_SDK") or os.path.expanduser("~/renpy-sdk")
    project = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    destination = "/tmp/web-%s" % version

    subprocess.run([os.path.join(sdk, "renpy.sh"), os.path.join(sdk, "launcher"),
                    "web_build", project, "--destination", destination], check=True)
    return destination


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", required=True)
    ap.add_argument("--dist", help="directory with the desktop archives")
    ap.add_argument("--web", help="directory with the web build")
    ap.add_argument("--build-web", action="store_true",
                    help="build the web release with the SDK into /tmp/web-<version>")
    ap.add_argument("--apk", help="directory holding the release APK")
    ap.add_argument("--host", default="desu@213.138.68.130")
    ap.add_argument("--root", default="/home/desu/srv/ascdn")
    ap.add_argument("--base-url", default="https://ascdn.mooo.com")
    ap.add_argument("--content", type=int, default=None, help="content pack version")
    args = ap.parse_args()

    content = args.content
    if content is None:
        with open(os.path.join(os.path.dirname(__file__), "..", "..", "game", "cdn.json"),
                  encoding="utf-8") as fh:
            content = json.load(fh)["content"]

    release = {"version": args.version, "content": content}

    if args.build_web:
        args.web = build_web(args.version)

    for name, suffix in PLATFORMS.items():
        if not args.dist:
            break
        path = os.path.join(args.dist, "bred-%s%s" % (args.version, suffix))
        if not os.path.exists(path):
            continue
        rsync(path, args.root + "/dl/", args.host)
        release[name] = "%s/dl/%s" % (args.base_url, os.path.basename(path))
        release["%s_size" % name] = os.path.getsize(path)
        release["%s_sha256" % name] = sha256(path)
        print("dl  %s" % os.path.basename(path))

    if args.apk:
        for entry in sorted(os.listdir(args.apk)):
            if not entry.endswith(".apk"):
                continue
            path = os.path.join(args.apk, entry)
            target = "bred-%s.apk" % args.version
            rsync(path, args.root + "/apk/" + target, args.host)
            release["android"] = "%s/apk/%s" % (args.base_url, target)
            release["android_size"] = os.path.getsize(path)
            release["android_sha256"] = sha256(path)
            print("apk %s" % target)

    if args.web:
        rsync(args.web + "/", args.root + "/", args.host,
              extra=["--exclude=" + e for e in WEB_EXCLUDES])
        release["web"] = args.base_url + "/"
        print("web %s" % args.web)

    tmp = "/tmp/updates.json"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(release, fh, ensure_ascii=False, indent=4)
        fh.write("\n")
    subprocess.run(["scp", "-q", tmp, "%s:%s/updates.json" % (args.host, args.root)], check=True)

    print(json.dumps(release, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.exit(main())
