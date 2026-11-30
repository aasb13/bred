"""Prepare sourced music for the novel: normalise, crossfade into a seamless
loop, and encode to OGG Vorbis for Ren'Py.

The story's beds were previously synthesised by `audio_gen.py`. They were clean
but they were not music — they read as noise under dialogue. These are real
tracks, all CC0 or CC BY from OpenGameArt, credited in `art/audio-credits.md`.

    python3 art/tools/music_prep.py <src.ogg> <out.ogg> [--lufs -21] [--fade 2]
    python3 art/tools/music_prep.py gain <in.ogg> <out.ogg> [--lufs -21]

Two steps, both deliberate:

1. Loudness is normalised to one target for the whole series. A single linear
   gain is tried first, because it keeps the track's own dynamics; when that
   gain would push the peak past -3 dBFS, a look-ahead limiter catches the peaks
   instead of the gain being backed off. Backing it off silently was the old
   behaviour, and it is why the denser beds shipped 4 dB under the rest and
   could not be heard under dialogue at all.
2. The loop seam is built, not hoped for: the last `fade` seconds are folded
   into the first `fade` seconds with an equal-power crossfade. A composed track
   almost never loops cleanly end-to-end, and a click at the loop point is the
   one defect a player hears immediately in a quiet scene.

`gain` is for a bed that is already looped and only sits at the wrong level: it
corrects loudness with the same limiter and leaves the seam untouched.

The level is set here rather than only in the script: the game plays music at
about 0.5 of the file's own level, so a bed prepared to -21 LUFS reaches the
player around -27 LUFS, which sits just under dialogue.
"""

import json
import os
import re
import subprocess
import sys


def ffmpeg(args):
    subprocess.run(["ffmpeg", "-y", "-v", "error"] + args, check=True)


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_streams",
         "-show_format", path],
        capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def measure(path):
    """Integrated loudness and true peak from ffmpeg's ebur128 filter."""
    out = subprocess.run(
        ["ffmpeg", "-v", "info", "-i", path, "-af", "ebur128=peak=true",
         "-f", "null", "-"],
        capture_output=True, text=True).stderr
    i = re.findall(r"I:\s+(-?\d+\.\d+)\s+LUFS", out)
    pk = re.findall(r"Peak:\s+(-?\d+\.\d+)\s+dBFS", out)
    return (float(i[-1]) if i else None, float(pk[-1]) if pk else None)


def duration(path):
    return float(probe(path)["format"]["duration"])


CEILING_DB = -3.0   # true peak the beds are allowed to reach
HEADROOM = 0.65     # the limiter's ceiling, a little under CEILING_DB


def normalise(src, dst, target_lufs, chain_after=""):
    """
    Apply the loudness correction to `src`, writing WAV to `dst`.

    A linear gain first; a limiter only when that gain would break the ceiling,
    so the target is reached whatever the material's density.
    """

    lufs, peak = measure(src)
    if lufs is None:
        raise SystemExit("could not measure loudness of %s" % src)

    gain = target_lufs - lufs
    limited = peak is not None and peak + gain > CEILING_DB

    fc = "[0:a]volume=%.3fdB" % gain
    if limited:
        fc += ",alimiter=limit=%.4f:level=disabled:attack=5:release=50" % HEADROOM
    fc += chain_after + "[out]"
    ffmpeg(["-i", src, "-filter_complex", fc, "-map", "[out]",
            "-ar", "44100", "-ac", "2", dst])
    return gain, limited


def encode(tmp, dst, bitrate="160k"):
    ffmpeg(["-i", tmp, "-c:a", "libvorbis", "-q:a", "5", "-b:a", bitrate, dst])
    os.remove(tmp)


def prep(src, dst, target_lufs=-21.0, fade=2.0, bitrate="160k"):
    dur = duration(src)
    body = dur - fade  # the tail is consumed by the crossfade

    raw = dst + ".tmp.wav"
    # Two copies of the track: the tail of the first crossfades over the head of
    # the second, and the result is cut to `body` so it loops without a seam.
    fc = ("[0:a]atrim=0:%f,asetpts=PTS-STARTPTS[a];"
          "[0:a]atrim=%f,asetpts=PTS-STARTPTS[b];"
          "[b][a]acrossfade=d=%f:c1=qsin:c2=qsin[out]"
          % (body, body, fade))
    looped = dst + ".loop.wav"
    ffmpeg(["-i", src, "-filter_complex", fc, "-map", "[out]",
            "-ar", "44100", "-ac", "2", looped])

    lufs_in, _ = measure(looped)
    gain, limited = normalise(looped, raw, target_lufs)
    os.remove(looped)

    encode(raw, dst, bitrate)

    lufs2, peak2 = measure(dst)
    return {
        "out": dst,
        "seconds": round(duration(dst), 1),
        "gain_db": round(gain, 2),
        "limited": limited,
        "lufs_in": lufs_in, "lufs_out": lufs2,
        "peak_out": peak2,
        "bytes": os.path.getsize(dst),
    }


def regrain(src, dst, target_lufs=-21.0, bitrate="160k"):
    """Level-only correction for a bed that is already looped."""

    raw = dst + ".tmp.wav"
    gain, limited = normalise(src, raw, target_lufs)
    encode(raw, dst, bitrate)

    lufs2, peak2 = measure(dst)
    return {
        "out": dst,
        "seconds": round(duration(dst), 1),
        "gain_db": round(gain, 2),
        "limited": limited,
        "lufs_out": lufs2,
        "peak_out": peak2,
        "bytes": os.path.getsize(dst),
    }



def seam_step(path, fade=2.0):
    """Mean abs difference across the loop point, versus the file's own average
    sample-to-sample step. A value near 1.0 means the seam is as smooth as the
    music it joins."""
    import numpy as np
    tmp = "/tmp/_seam.wav"
    ffmpeg(["-i", path, "-ac", "1", "-ar", "22050", tmp])
    import wave
    with wave.open(tmp, "rb") as w:
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    os.remove(tmp)
    step = np.abs(np.diff(data)).mean()
    seam = abs(float(data[0]) - float(data[-1]))
    return {"seam": round(float(seam), 1), "avg_step": round(float(step), 1),
            "ratio": round(float(seam / max(step, 1e-6)), 3)}


if __name__ == "__main__":
    args = sys.argv[1:]
    mode = "prep"
    if args and args[0] == "gain":
        mode = "gain"
        args = args[1:]

    if len(args) < 2:
        print(__doc__)
        sys.exit(1)

    src, dst = args[0], args[1]
    target = -21.0
    if "--lufs" in args:
        target = float(args[args.index("--lufs") + 1])
    fade = 2.0
    if "--fade" in args:
        fade = float(args[args.index("--fade") + 1])

    if mode == "gain":
        r = regrain(src, dst, target_lufs=target)
    else:
        r = prep(src, dst, target_lufs=target, fade=fade)
        r.update(seam_step(dst, fade=fade))
    print(json.dumps(r))
