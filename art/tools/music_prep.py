"""Prepare sourced music for the novel: normalise, crossfade into a seamless
loop, and encode to OGG Vorbis for Ren'Py.

The story's beds were previously synthesised by `audio_gen.py`. They were clean
but they were not music — they read as noise under dialogue. These are real
tracks, all CC0 or CC BY from OpenGameArt, credited in `art/audio-credits.md`.

    python3 art/tools/music_prep.py <src.ogg> <out.ogg> [--lufs -21] [--fade 2]

Two steps, both deliberate:

1. Loudness is normalised with a single linear gain so the track keeps its own
   dynamics. Target is lower than a music release because these play under
   dialogue: about -21 LUFS integrated, true peak at or under -3 dBFS.
2. The loop seam is built, not hoped for: the last `fade` seconds are folded
   into the first `fade` seconds with an equal-power crossfade. A composed track
   almost never loops cleanly end-to-end, and a click at the loop point is the
   one defect a player hears immediately in a quiet scene.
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


def prep(src, dst, target_lufs=-21.0, fade=2.0, bitrate="160k"):
    lufs, peak = measure(src)
    if lufs is None:
        raise SystemExit("could not measure loudness of %s" % src)

    gain = target_lufs - lufs
    # Never let the correction push a peak above -3 dBFS.
    if peak is not None and peak + gain > -3.0:
        gain = -3.0 - peak

    dur = duration(src)
    body = dur - fade  # the tail is consumed by the crossfade

    tmp = dst + ".tmp.wav"
    # Two copies of the track: the tail of the first crossfades over the head of
    # the second, and the result is cut to `body` so it loops without a seam.
    fc = ("[0:a]atrim=0:%f,asetpts=PTS-STARTPTS[a];"
          "[0:a]atrim=%f,asetpts=PTS-STARTPTS[b];"
          "[b][a]acrossfade=d=%f:c1=qsin:c2=qsin,volume=%.3fdB[out]"
          % (body, body, fade, gain))
    ffmpeg(["-i", src, "-filter_complex", fc, "-map", "[out]",
            "-ar", "44100", "-ac", "2", tmp])

    ffmpeg(["-i", tmp, "-c:a", "libvorbis", "-q:a", "5", "-b:a", bitrate, dst])
    os.remove(tmp)

    lufs2, peak2 = measure(dst)
    return {
        "out": dst,
        "seconds": round(duration(dst), 1),
        "gain_db": round(gain, 2),
        "lufs_in": lufs, "lufs_out": lufs2,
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
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    src, dst = sys.argv[1], sys.argv[2]
    target = -21.0
    if "--lufs" in sys.argv:
        target = float(sys.argv[sys.argv.index("--lufs") + 1])
    fade = 2.0
    if "--fade" in sys.argv:
        fade = float(sys.argv[sys.argv.index("--fade") + 1])
    r = prep(src, dst, target_lufs=target, fade=fade)
    r.update(seam_step(dst, fade=fade))
    print(json.dumps(r))
