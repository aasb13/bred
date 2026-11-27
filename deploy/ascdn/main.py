"""Static server for the browser build of МАШИНА.

Ren'Py's web build is a handful of large files (`renpy.data`, `renpy.wasm`,
`game.zip`) plus a directory of individual assets that the page pulls while the
menu is already up. Nginx would do this in three lines, but the host already runs
its own TLS proxy and nothing may be installed on it, so this is the whole server:
FastAPI answers GET and HEAD, supports Range requests for the big files, and sets
the MIME types that browsers refuse to guess.

    uv run uvicorn main:app --host 127.0.0.1 --port 8123

Two caching rules, because they are opposite: `index.html`, `game.zip` and
`renpy.data` carry no version in their name, so they must revalidate; everything
under `/game/` and `/icons/` is content-addressed by the build and can be cached
for a year.
"""

import os
import re

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, PlainTextResponse, Response

ROOT = os.path.dirname(os.path.abspath(__file__))
STATIC = os.environ.get("ASCDN_ROOT", os.path.join(ROOT, "srv", "ascdn"))

MIME = {
    ".wasm": "application/wasm",
    ".data": "application/octet-stream",
    ".js": "text/javascript; charset=utf-8",
    ".json": "application/json",
    ".webp": "image/webp",
    ".ogg": "audio/ogg",
    ".zip": "application/zip",
    ".symbols": "application/octet-stream",
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".txt": "text/plain; charset=utf-8",
    ".png": "image/png",
    ".ico": "image/x-icon",
    ".svg": "image/svg+xml",
    ".mp4": "video/mp4",
}

CACHE_FOREVER = ("/game/", "/icons/")
NO_CACHE = ("index.html", "game.zip", "renpy.data", "renpy.wasm", "manifest.json")

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)


def resolve(path):
    """Map a URL path to a file inside STATIC, or None if it escapes."""
    path = path.lstrip("/")
    if not path:
        path = "index.html"
    full = os.path.normpath(os.path.join(STATIC, path))
    if not full.startswith(os.path.abspath(STATIC) + os.sep) and full != os.path.abspath(STATIC):
        return None
    return full if os.path.isfile(full) else None


def headers_for(path, url):
    ext = os.path.splitext(path)[1].lower()
    headers = {"Content-Type": MIME.get(ext, "application/octet-stream")}
    if not ext:
        headers["Content-Type"] = "text/html; charset=utf-8"
    if any(url.startswith(prefix) for prefix in CACHE_FOREVER) and "/game.zip" not in url:
        headers["Cache-Control"] = "public, max-age=31536000, immutable"
    elif os.path.basename(path) in NO_CACHE or ext == ".html":
        headers["Cache-Control"] = "no-cache"
    else:
        headers["Cache-Control"] = "public, max-age=3600"
    return headers


def parse_range(value, size):
    """Return (start, end) inclusive, or None when the header is absent or useless."""
    if not value:
        return None
    m = re.match(r"bytes=(\d*)-(\d*)$", value.strip())
    if not m:
        return None
    first, last = m.groups()
    if first == "" and last == "":
        return None
    if first == "":
        start, end = size - int(last), size - 1
    else:
        start = int(first)
        end = int(last) if last else size - 1
    start = max(0, start)
    end = min(size - 1, end)
    if start > end:
        return None
    return start, end


@app.api_route("/{path:path}", methods=["GET", "HEAD"])
def serve(path: str, request: Request):
    full = resolve(path)
    if full is None:
        return PlainTextResponse("not found", status_code=404)

    headers = headers_for(full, request.url.path)
    size = os.path.getsize(full)
    range_header = request.headers.get("range")
    span = parse_range(range_header, size) if range_header else None

    if span:
        start, end = span
        headers["Content-Range"] = "bytes %d-%d/%d" % (start, end, size)
        headers["Accept-Ranges"] = "bytes"
        with open(full, "rb") as f:
            f.seek(start)
            chunk = f.read(end - start + 1)
        if request.method == "HEAD":
            chunk = b""
        return Response(content=chunk, status_code=206, headers=headers)

    headers["Accept-Ranges"] = "bytes"
    if request.method == "HEAD":
        headers["Content-Length"] = str(size)
        return Response(content=b"", headers=headers)
    return FileResponse(full, headers=headers)
