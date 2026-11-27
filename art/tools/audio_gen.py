#!/usr/bin/env python3
"""Procedural audio for «Ночь фейерверков» (bred).

No audio model exists for this project, so every file is synthesised here from
numpy primitives:

  * white noise shaped to pink (1/sqrt(f)) and brown (leaky integrator) spectra,
  * hand-written RBJ second-order biquads (lowpass / highpass / bandpass /
    peaking), run statically or block-wise with a moving cutoff,
  * slow LFO modulation of both amplitude and cutoff,
  * convolution reverb against synthesised exponentially-decaying noise
    impulse responses whose decay is frequency dependent (bright early, dark tail),
  * stereo width from independently realised noise per channel, with the sub
    band kept mono so the beds survive a mono fold-down.

Ambient beds are made loopable by the equal-power crossfade method: generate
N+L samples, then blend samples [N:N+L] into [0:L] with sin/cos gains. That makes
out[0] == x[N] (the true continuation of x[N-1]) and out[L-1] == x[L-1] (which is
followed by x[L]), so both the sample value and its slope are continuous across
the wrap point. Every layer is generated with a 3 s pre-roll that is discarded,
so no IIR filter startup transient survives into the loop.

Usage:
    python3 art/tools/audio_gen.py            # rebuild every file + report
    python3 art/tools/audio_gen.py --report   # measure what is already on disk

Requires numpy; scipy is used when present (faster IIR + FFT convolution) and the
fallbacks below are functionally identical, just slower. ffmpeg/ffprobe on PATH
are needed for ebur128 loudness measurement and Vorbis encoding.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import struct
import subprocess
import zlib
import sys
from pathlib import Path

import numpy as np

try:  # optional accelerator
    from scipy.signal import fftconvolve as _sp_fftconvolve
    from scipy.signal import lfilter as _sp_lfilter
except Exception:  # pragma: no cover
    _sp_fftconvolve = None
    _sp_lfilter = None

SR = 44100
TAU = 2.0 * np.pi

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "game" / "audio" / "fw"
TMP = Path("/tmp/fw_audio")

LUFS_TARGET = -24.0  # beds; the brief asks for -26..-22
TP_CEIL = -3.0


# --------------------------------------------------------------------------
# 1. DSP primitives
# --------------------------------------------------------------------------

def _iir_loop(b, a, x, zi=None):
    """Direct-form-II-transposed IIR, used only when scipy is absent."""
    n = len(x)
    y = np.empty(n, dtype=np.float64)
    if zi is None:
        z1, z2 = 0.0, 0.0
    else:
        z1, z2 = float(zi[0]), float(zi[1])
    b0, b1, b2 = b[0], b[1], b[2]
    a1, a2 = a[1], a[2]
    xl = x.tolist()
    yl = y  # write in place
    for i in range(n):
        xi = xl[i]
        yi = b0 * xi + z1
        z1 = b1 * xi - a1 * yi + z2
        z2 = b2 * xi - a2 * yi
        yl[i] = yi
    return y, np.array([z1, z2])


def iir(b, a, x):
    if _sp_lfilter is not None:
        return _sp_lfilter(b, a, x)
    return _iir_loop(b, a, x)[0]


def iir_zi(b, a, x, zi):
    if _sp_lfilter is not None:
        return _sp_lfilter(b, a, x, zi=zi)
    return _iir_loop(b, a, x, zi)


def fftconvolve(x, h):
    if _sp_fftconvolve is not None:
        return _sp_fftconvolve(x, h)
    n = len(x) + len(h) - 1
    nfft = 1 << int(math.ceil(math.log2(n)))
    return np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(h, nfft), nfft)[:n]


def biquad_coeffs(kind, f0, sr=SR, q=0.7071, gain_db=0.0):
    """RBJ audio-EQ-cookbook biquad, normalised so a[0] == 1."""
    f0 = float(min(max(f0, 8.0), sr * 0.45))
    w0 = TAU * f0 / sr
    cw, sw = math.cos(w0), math.sin(w0)
    alpha = sw / (2.0 * q)
    A = 10.0 ** (gain_db / 40.0)
    if kind == "lp":
        b = [(1 - cw) / 2, 1 - cw, (1 - cw) / 2]
        a = [1 + alpha, -2 * cw, 1 - alpha]
    elif kind == "hp":
        b = [(1 + cw) / 2, -(1 + cw), (1 + cw) / 2]
        a = [1 + alpha, -2 * cw, 1 - alpha]
    elif kind == "bp":  # constant 0 dB peak gain
        b = [alpha, 0.0, -alpha]
        a = [1 + alpha, -2 * cw, 1 - alpha]
    elif kind == "notch":
        b = [1.0, -2 * cw, 1.0]
        a = [1 + alpha, -2 * cw, 1 - alpha]
    elif kind == "peak":
        b = [1 + alpha * A, -2 * cw, 1 - alpha * A]
        a = [1 + alpha / A, -2 * cw, 1 - alpha / A]
    elif kind == "lowshelf":
        s = 2 * math.sqrt(A) * alpha
        b = [A * ((A + 1) - (A - 1) * cw + s),
             2 * A * ((A - 1) - (A + 1) * cw),
             A * ((A + 1) - (A - 1) * cw - s)]
        a = [(A + 1) + (A - 1) * cw + s,
             -2 * ((A - 1) + (A + 1) * cw),
             (A + 1) + (A - 1) * cw - s]
    elif kind == "highshelf":
        s = 2 * math.sqrt(A) * alpha
        b = [A * ((A + 1) + (A - 1) * cw + s),
             -2 * A * ((A - 1) + (A + 1) * cw),
             A * ((A + 1) + (A - 1) * cw - s)]
        a = [(A + 1) - (A - 1) * cw + s,
             2 * ((A - 1) - (A + 1) * cw),
             (A + 1) - (A - 1) * cw - s]
    else:
        raise ValueError(kind)
    a0 = a[0]
    return np.array([b[0] / a0, b[1] / a0, b[2] / a0]), np.array([1.0, a[1] / a0, a[2] / a0])


def filt(x, kind, f0, q=0.7071, gain_db=0.0):
    b, a = biquad_coeffs(kind, f0, q=q, gain_db=gain_db)
    return iir(b, a, x)


def tv_filt(x, kind, f_curve, q=0.8, block=256):
    """Biquad whose cutoff follows f_curve (in Hz), coefficients re-derived per block."""
    y = np.empty_like(x)
    zi = np.zeros(2)
    n = len(x)
    for i in range(0, n, block):
        seg = x[i:i + block]
        b, a = biquad_coeffs(kind, f_curve[i], q=q)
        y[i:i + block], zi = iir_zi(b, a, seg, zi)
    return y


def white(n, rng):
    return rng.standard_normal(n)


def pink(n, rng):
    """White noise shaped to a 1/f power spectrum in the frequency domain."""
    X = np.fft.rfft(rng.standard_normal(n))
    f = np.fft.rfftfreq(n, 1.0 / SR)
    f[0] = f[1]
    X *= 1.0 / np.sqrt(f)
    X[0] = 0.0
    x = np.fft.irfft(X, n)
    return x / (x.std() + 1e-12)


def brown(n, rng, leak=0.999):
    """Brownian noise: leaky integration of white, cornered near 7 Hz."""
    x = iir([1.0], [1.0, -leak], rng.standard_normal(n))
    x = x - x.mean()
    return x / (x.std() + 1e-12)


def rand_curve(n, rng, points, smooth_sec=0.05):
    """Periodic, smoothed random control curve with unit standard deviation."""
    xs = np.linspace(0.0, n, points, endpoint=False)
    vs = rng.standard_normal(points)
    c = np.interp(np.arange(n), np.append(xs, n), np.append(vs, vs[0]))
    k = 1.0 - math.exp(-1.0 / (SR * smooth_sec))
    c = iir([k], [1.0, k - 1.0], c)
    return c / (c.std() + 1e-12)


def sine(t, f, phase=0.0):
    return np.sin(TAU * f * t + phase)


def noiseburst(dur, rng, tau=0.05, hp=200.0, lp=2000.0, attack=0.004, kind="pink"):
    n = int(dur * SR)
    w = pink(n, rng) if kind == "pink" else white(n, rng)
    w = filt(filt(w, "hp", hp), "lp", lp)
    tt = np.arange(n) / SR
    env = np.exp(-tt / tau) * (1.0 - np.exp(-tt / attack))
    x = w * env
    return x / (np.max(np.abs(x)) + 1e-12)


def lowthump(dur, f0, f1, tau, attack=0.005):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (tt / max(dur, 1e-6))
    ph = TAU * np.cumsum(f) / SR
    env = np.exp(-tt / tau) * (1.0 - np.exp(-tt / attack))
    return np.sin(ph) * env


def reverb_ir(t60, rng, predelay=0.02, damp=4200.0, brightness=0.35):
    """Noise burst with an exponential decay, split into a bright fast and a dark
    slow band so the tail darkens as it dies the way a real room does."""
    n = int(t60 * SR)
    idx = np.arange(n)
    decay = np.exp(-6.907755 * idx / n)  # -60 dB at t60
    noise = rng.standard_normal(n)
    lo = filt(filt(noise, "lp", 900.0), "lp", 900.0) * decay
    hi = filt(noise, "hp", damp * 0.55) * (decay ** 2.4)
    ir = lo + brightness * hi
    ir = np.concatenate([np.zeros(int(predelay * SR)), ir])
    ir *= np.exp(-3.0 * np.arange(len(ir)) / len(ir))  # no squared-off end
    return ir / (np.sqrt(np.sum(ir ** 2)) + 1e-12)


def reverb(x, t60=2.0, rng=None, predelay=0.02, damp=4200.0, brightness=0.35, wet=0.4):
    """wet is the tail's peak relative to the dry peak, so the hit always leads."""
    ir = reverb_ir(t60, rng, predelay, damp, brightness)
    w = fftconvolve(x, ir)[:len(x)]
    w = w / (np.max(np.abs(w)) + 1e-12) * (wet * np.max(np.abs(x)))
    return x + w


def seamless(x, n_loop, n_xfade):
    """Equal-power crossfade of the generated tail into the head."""
    out = x[:, :n_loop].copy()
    L = n_xfade
    tt = np.arange(L) / L
    g_head = np.sin(0.5 * np.pi * tt)   # 0 -> 1
    g_tail = np.cos(0.5 * np.pi * tt)   # 1 -> 0
    out[:, :L] = out[:, :L] * g_head + x[:, n_loop:n_loop + L] * g_tail
    return out


class Bed:
    """Sample clock for one build: a 3 s pre-roll, then the loop, then the tail."""

    def __init__(self, seconds, xfade=1.5, preroll=3.0):
        self.N = int(round(seconds * SR))
        self.L = int(round(xfade * SR))
        self.P = int(round(preroll * SR))
        self.n = self.P + self.N + self.L
        self.t = (np.arange(self.n) - self.P) / SR  # seconds, 0 at the loop start
        self.sec = seconds

    def finish(self, left, right, exact=False):
        """Master the bed. `exact` is for a signal that is already periodic with
        period N: the loop is cut straight out instead of crossfaded, because a
        crossfade would blend a periodic pattern with its own copy."""
        out = np.stack([left, right])
        for ch in range(2):
            dc = out[ch].mean()
            out[ch] = filt(out[ch] - dc, "hp", 22.0, q=0.6)
        out = out[:, self.P:]   # trim only after filtering, so the DC blocker's own
                                # startup transient stays in the discarded pre-roll
        peak = np.max(np.abs(out)) + 1e-12
        out = out * (0.5 / peak)  # headroom so the equal-power blend cannot overshoot
        if exact:
            out = out[:, : self.N]
        else:
            out = seamless(out, self.N, self.L)
        return out


# --------------------------------------------------------------------------
# 2. Beds
# --------------------------------------------------------------------------

def build_night(rng):
    """Everything switched off: sub drone, distant wind, a faint high shimmer."""
    b = Bed(84.0, 1.5)
    t = b.t

    # --- drone: detuned sine pairs, identical in both channels (mono-safe low end)
    drone = np.zeros(b.n)
    for f, amp in ((27.5, 0.10), (41.20, 0.26), (41.33, 0.21), (55.00, 0.22),
                   (55.11, 0.17), (82.41, 0.20), (82.68, 0.14), (110.0, 0.08)):
        drone += amp * sine(t, f, rng.uniform(0, TAU))
    drone *= 0.86 + 0.14 * np.sin(TAU * t / 42.0)  # one very slow breath

    # --- wind: brown noise through a cutoff that wanders
    def wind_layer(seed, base, depth, cycles, level):
        r = np.random.default_rng(seed)
        w = brown(b.n, r)
        cut = base * (1.0 + depth * np.sin(TAU * cycles[0] * t / b.N + 0.7)
                      + depth * 0.6 * np.sin(TAU * cycles[1] * t / b.N + 2.1))
        w = tv_filt(w, "hp", np.full(b.n, 95.0), q=0.7)
        w = tv_filt(w, "lp", cut, q=0.9)
        amp = 1.0 + 0.45 * np.sin(TAU * cycles[2] * t / b.N + 1.3)
        w = w * amp
        return level * w / (np.std(w) + 1e-12)

    left = drone + wind_layer(11, 460.0, 0.45, (3, 7, 2), 0.85)
    right = drone + wind_layer(12, 470.0, 0.45, (3, 7, 2), 0.85)

    # --- a second, higher, thinner gust band, decorrelated per side
    for ch, seed in ((0, 21), (1, 22)):
        r = np.random.default_rng(seed)
        g = pink(b.n, r)
        cut = 900.0 + 500.0 * np.sin(TAU * 5 * t / b.N + seed)
        g = tv_filt(g, "bp", cut, q=2.6)
        g *= (0.35 + 0.65 * np.clip(np.sin(TAU * 8 * t / b.N + seed * 0.1), 0, 1) ** 2)
        g = 0.20 * g / (np.std(g) + 1e-12)
        if ch == 0:
            left = left + g
        else:
            right = right + g

    # --- faint high shimmer: air, not a whine
    for ch, seed in ((0, 31), (1, 32)):
        r = np.random.default_rng(seed)
        s = filt(white(b.n, r), "hp", 5800.0, q=0.7)
        s = filt(s, "lp", 12000.0, q=0.7)
        s *= 0.55 + 0.45 * np.sin(TAU * 4 * t / b.N + seed)
        s = 0.075 * s / (np.std(s) + 1e-12)
        if ch == 0:
            left = left + s
        else:
            right = right + s

    return b.finish(left, right)


def build_festival(rng):
    """Distant crowd, slow swells, far firework thumps, a warm low pad."""
    b = Bed(76.0, 1.5)
    t = b.t
    hr = TAU * t / b.N  # one cycle of the loop, for periodic LFOs

    def crowd(seed, seed2):
        r = np.random.default_rng(seed)
        c = pink(b.n, r)
        c = filt(c, "hp", 260.0, q=0.7)
        c = filt(filt(c, "lp", 2400.0), "lp", 3000.0)
        c = filt(c, "peak", 520.0, q=1.1, gain_db=4.0)   # vowel-ish body
        c = filt(c, "peak", 1180.0, q=1.4, gain_db=3.0)
        r2 = np.random.default_rng(seed2)
        babble = (0.55
                  + 0.30 * np.clip(rand_curve(b.n, r2, int(b.sec * 1.8), 0.09), -1.2, 2.0)
                  + 0.22 * np.clip(rand_curve(b.n, r2, int(b.sec * 4.5), 0.05), -1.2, 2.0))
        swell = 0.55 + 0.45 * np.sin(hr * 2 + seed) * np.sin(hr * 1 + 0.9 * seed)
        c = c * np.clip(babble, 0.04, None) * np.clip(swell, 0.05, None)
        return c / (np.std(c) + 1e-12)

    left = 0.34 * crowd(41, 42)
    right = 0.34 * crowd(43, 44)

    # warm low pad: an open fifth, no melody, no motion beyond slow beating
    pad = np.zeros(b.n)
    for f, amp, ph in ((110.0, 0.34, 0.0), (110.28, 0.28, 1.7), (164.81, 0.22, 3.1),
                       (164.95, 0.18, 0.4), (220.0, 0.09, 2.2)):
        pad += amp * sine(t, f, ph)
    pad *= 0.75 + 0.25 * np.sin(hr * 3 + 0.5)
    pad = filt(pad, "lp", 700.0, q=0.7)
    left = left + 0.30 * pad
    right = right + 0.30 * pad

    # far fireworks: a soft thud plus a long, heavily damped tail
    for when, strength, seed in ((9.5, 0.75, 51), (28.0, 0.5, 52), (47.5, 0.62, 53), (66.0, 0.4, 54)):
        r = np.random.default_rng(seed)
        start = b.P + int(when * SR)
        m = int(1.6 * SR)
        thud = lowthump(1.6, 88.0, 46.0, 0.20) * 0.9
        nz = noiseburst(1.6, r, tau=0.06, hp=90.0, lp=900.0) * 0.35
        mono = thud + nz
        mono = reverb(mono, t60=2.4, rng=r, predelay=0.05, damp=1800.0, brightness=0.18, wet=0.55)
        mono = filt(mono, "lp", 1500.0, q=0.7)
        mono = 0.85 * strength * mono / (np.max(np.abs(mono)) + 1e-12)
        right_delay = np.concatenate([np.zeros(23), mono[:-23]])
        left[start:start + len(mono)] += mono
        right[start:start + len(mono)] += right_delay * 0.94

    return b.finish(left, right)


def build_tension(rng):
    """A closer, beating drone; a rising filtered noise; occasional sub thumps."""
    b = Bed(68.0, 1.5)
    t = b.t
    hr = TAU * t / b.N

    drone = np.zeros(b.n)
    for f, amp in ((36.0, 0.13), (48.0, 0.30), (48.72, 0.28), (96.0, 0.26),
                   (96.94, 0.22), (144.0, 0.11)):
        drone += amp * sine(t, f, rng.uniform(0, TAU))
    drone *= 0.85 + 0.15 * np.sin(hr * 1 + 1.1)

    # slow rising noise: a bandpass sweeping up one octave and back, per channel
    def rise(seed, phase):
        r = np.random.default_rng(seed)
        n_ = pink(b.n, r)
        pos = 0.5 - 0.5 * np.cos(hr + phase)
        cut = 260.0 * (2400.0 / 260.0) ** pos
        n_ = tv_filt(n_, "bp", cut, q=3.2)
        n_ *= (0.35 + 0.65 * pos)
        return n_ / (np.std(n_) + 1e-12)

    left = drone + 0.70 * rise(61, 0.0)
    right = drone + 0.70 * rise(62, 0.35)

    # a thin resonance that keeps the ear on edge
    for ch, seed in ((0, 71), (1, 72)):
        r = np.random.default_rng(seed)
        s = filt(white(b.n, r), "bp", 1520.0, q=14.0)
        s *= 0.5 + 0.5 * np.sin(hr * 6 + seed)
        s = 0.07 * s / (np.std(s) + 1e-12)
        if ch == 0:
            left = left + s
        else:
            right = right + s

    # sub thumps, felt more than heard
    for when, strength, seed in ((12.0, 0.9, 81), (33.5, 0.7, 82), (51.0, 1.0, 83)):
        r = np.random.default_rng(seed)
        start = b.P + int(when * SR)
        m = lowthump(1.1, 62.0, 38.0, 0.22, attack=0.008)
        m = m + 0.25 * noiseburst(1.1, r, tau=0.05, hp=40.0, lp=300.0)
        m = reverb(m, t60=1.4, rng=r, predelay=0.03, damp=900.0, brightness=0.1, wet=0.3)
        m = filt(m, "lp", 400.0, q=0.7)
        m = 1.45 * strength * m / (np.max(np.abs(m)) + 1e-12)
        left[start:start + len(m)] += m
        right[start:start + len(m)] += m

    return b.finish(left, right)


def build_dawn(rng):
    """Cold and sparse: high pad with long gaps, a hint of sea, thin air."""
    b = Bed(80.0, 1.5)
    t = b.t

    def bump(center, width):
        return np.exp(-(((t - center) / width) ** 2))

    # three voices that appear and disappear, never together
    voices = (
        (493.88, ((6.0, 5.0), (40.0, 7.0), (66.0, 4.0))),
        (659.26, ((16.0, 6.0), (48.0, 5.0), (72.0, 6.0))),
        (987.77, ((30.0, 4.0), (58.0, 5.0))),
    )
    pad_l = np.zeros(b.n)
    pad_r = np.zeros(b.n)
    for i, (f, humps) in enumerate(voices):
        env = np.zeros(b.n)
        for center, width in humps:
            env = np.maximum(env, bump(center, width))
        vib = 1.0 + 0.0035 * np.sin(TAU * 0.19 * t + i)
        ph = TAU * np.cumsum(f * vib) / SR
        v = np.sin(ph) * env
        v += 0.12 * np.sin(2 * ph) * env  # a little body
        v = filt(v, "lp", 4000.0, q=0.7)
        pan = 0.5 + 0.18 * math.sin(i * 2.1)
        pad_l += (0.16 / (1 + i * 0.5)) * v * (1.0 - pan)
        pad_r += (0.16 / (1 + i * 0.5)) * v * pan

    # sea: long irregular swells, lowpassed, decorrelated per side
    def sea(seed, cycles):
        r = np.random.default_rng(seed)
        w = pink(b.n, r)
        w = filt(filt(w, "hp", 340.0), "lp", 1500.0)
        env = (0.30 + 0.70 * np.clip(np.sin(TAU * cycles[0] * t / 80.0 + 0.4), 0, 1) ** 2
               * (0.6 + 0.4 * np.clip(np.sin(TAU * cycles[1] * t / 80.0 + 2.0), 0, 1)))
        w = w * env
        return w / (np.std(w) + 1e-12)

    left = pad_l + 0.20 * sea(91, (5, 11))
    right = pad_r + 0.20 * sea(92, (5, 11))

    # a low rumble under the waves
    rum = filt(brown(b.n, rng), "lp", 220.0, q=0.7)
    rum *= 0.5 + 0.5 * np.clip(np.sin(TAU * 5 * t / 80.0 + 1.0), 0, 1)
    rum = 0.16 * rum / (np.std(rum) + 1e-12)
    left = left + rum
    right = right + rum

    # cold air
    for ch, seed in ((0, 95), (1, 96)):
        r = np.random.default_rng(seed)
        s = filt(white(b.n, r), "hp", 7200.0, q=0.7)
        s = 0.035 * s / (np.std(s) + 1e-12)
        if ch == 0:
            left = left + s
        else:
            right = right + s

    return b.finish(left, right)


def build_rain(rng):
    """Дождь за окном: три полосы шума и редкая капель, без музыки."""
    b = Bed(72.0, 2.0)
    t = b.t
    chans = []
    for _ in range(2):
        hiss = filt(filt(pink(b.n, rng), "hp", 1400.0), "lp", 6800.0)
        body = filt(pink(b.n, rng), "lp", 900.0)
        low = filt(brown(b.n, rng), "lp", 220.0)
        amp = 0.55 + 0.45 * np.sin(TAU * 0.037 * t + rng.uniform(0, TAU))
        hiss = hiss * (0.55 + 0.45 * amp) * 0.30
        body = body * (0.60 + 0.40 * (1.0 - amp)) * 0.55
        low = low * 0.45
        drops = np.zeros(b.n)
        for _d in range(int(72 * 2.4)):
            at = int(rng.uniform(0, b.n - SR * 0.08))
            ln = int(0.045 * SR)
            tt = np.arange(ln) / SR
            f = rng.uniform(1400.0, 3600.0)
            drops[at:at + ln] += (np.sin(TAU * f * tt) * np.exp(-tt / 0.008)
                                  * rng.uniform(0.05, 0.16))
        chans.append(hiss + body + low + drops)
    return b.finish(chans[0], chans[1])


def build_service(rng):
    """Гул сервиса: ровный, холодный, чуть вентиляторный. Он не меняется."""
    b = Bed(64.0, 2.0)
    t = b.t
    drone = np.zeros(b.n)
    for f, amp in ((55.0, 0.30), (55.31, 0.24), (82.5, 0.16), (110.0, 0.12), (164.9, 0.06)):
        drone += amp * np.sin(TAU * f * t + rng.uniform(0, TAU))
    fan = filt(pink(b.n, rng), "bp", 240.0, q=0.9)
    fan *= 0.30 * (0.6 + 0.4 * np.sin(TAU * 7.3 * t))
    air = filt(pink(b.n, rng), "hp", 2600.0) * 0.045
    tone = np.sin(TAU * 1975.0 * t + 0.7 * np.sin(TAU * 0.11 * t)) * 0.025
    mono = drone + fan + air + tone
    wide = filt(pink(b.n, rng), "bp", 3200.0, q=1.4) * 0.020
    return b.finish(mono + wide, mono - wide)


def build_hum(rng):
    """Гул привода: живой, чуть неровный, как большая машина под ногами."""
    b = Bed(70.0, 2.0)
    t = b.t
    drone = np.zeros(b.n)
    for f, amp in ((38.0, 0.34), (38.21, 0.26), (76.0, 0.14), (114.0, 0.08), (152.4, 0.04)):
        drone += amp * np.sin(TAU * f * t + rng.uniform(0, TAU))
    wobble = 1.0 + 0.06 * np.sin(TAU * 0.09 * t) + 0.03 * np.sin(TAU * 0.31 * t + 1.1)
    drone *= wobble
    air = filt(pink(b.n, rng), "bp", 620.0, q=0.8) * 0.13
    fan = filt(pink(b.n, rng), "lp", 240.0) * 0.10
    mono = drone + air + fan
    wide = filt(pink(b.n, rng), "bp", 1800.0, q=1.2) * 0.030
    return b.finish(mono + wide, mono - wide)


def build_rt_impact(rng):
    """Попадание торпеды: сухой треск, металлический звон, короткий хвост."""
    dur = 2.2
    n = int(dur * SR)
    x = np.zeros(n)
    crack = noiseburst(0.4, rng, tau=0.035, hp=1200.0, lp=9500.0, attack=0.0008)
    thud = lowthump(1.4, 95.0, 33.0, 0.30, attack=0.002)
    thud = thud / (np.max(np.abs(thud)) + 1e-12)
    x[: len(crack)] += crack
    x[: len(thud)] += thud
    for f, amp, tau in ((1180.0, 0.10, 0.30), (1730.0, 0.07, 0.22), (2610.0, 0.05, 0.16)):
        rn = int(1.2 * SR)
        tt = np.arange(rn) / SR
        ring = np.sin(TAU * f * tt + rng.uniform(0, TAU)) * np.exp(-tt / tau) * amp
        x[:rn] += ring
    x = filt(filt(x, "lp", 7000.0, q=0.7), "hp", 28.0, q=0.7)
    fade = int(0.35 * SR)
    x[-fade:] *= np.cos(np.linspace(0, 0.5 * np.pi, fade)) ** 2
    return _stereo(x, 10.0)


def build_radio(rng):
    """Щелчок и шипение рации перед репликой."""
    dur = 0.55
    n = int(dur * SR)
    tt = np.arange(n) / SR
    click = noiseburst(0.03, rng, tau=0.003, hp=1800.0, lp=9000.0, attack=0.0004) * 0.5
    hiss = filt(pink(n, rng), "bp", 2200.0, q=0.7)
    hiss *= np.exp(-tt / 0.35) * (1.0 - np.exp(-tt / 0.004)) * 0.35
    x = hiss
    x[: len(click)] += click
    x[-int(0.08 * SR):] *= np.cos(np.linspace(0, 0.5 * np.pi, int(0.08 * SR))) ** 2
    return _stereo(x, 2.0)


def build_tokens(rng):
    """Щелчок списания: одна короткая нота, никакого хвоста."""
    dur = 0.20
    n = int(dur * SR)
    tt = np.arange(n) / SR
    ping = (np.sin(TAU * 1180.0 * tt) * 0.55 + np.sin(TAU * 2360.0 * tt) * 0.18)
    ping *= np.exp(-tt / 0.030) * (1.0 - np.exp(-tt / 0.0015))
    tick = noiseburst(0.02, rng, tau=0.004, hp=2600.0, lp=9000.0, attack=0.0005) * 0.35
    x = ping.copy()
    x[: len(tick)] += tick
    x = filt(x, "hp", 260.0, q=0.7)
    x[-int(0.01 * SR):] *= np.linspace(1.0, 0.0, int(0.01 * SR))
    return _stereo(x, 0.0)


def build_paywall(rng):
    """Сухой удар: карта не прошла. Без реверберации, без надежды."""
    dur = 0.9
    n = int(dur * SR)
    tt = np.arange(n) / SR
    thud = np.sin(TAU * np.cumsum(72.0 * (38.0 / 72.0) ** (tt / dur)) / SR)
    thud *= np.exp(-tt / 0.16) * (1.0 - np.exp(-tt / 0.003))
    knock = noiseburst(0.09, rng, tau=0.012, hp=300.0, lp=2400.0, attack=0.001) * 0.4
    x = thud / (np.max(np.abs(thud)) + 1e-12)
    x[: len(knock)] += knock
    x = filt(filt(x, "lp", 3200.0, q=0.7), "hp", 34.0, q=0.7)
    x[-int(0.12 * SR):] *= np.cos(np.linspace(0, 0.5 * np.pi, int(0.12 * SR))) ** 2
    return _stereo(x, 6.0)


def build_heart(rng):
    """20 beats over 24 s, exactly periodic, so the loop closes on itself."""
    period = 1.2
    beats = 20
    offset = 0.6   # first beat, so the loop point sits in the pause between beats
    b = Bed(period * beats, 1.2, preroll=2.4)
    t = b.t
    left = np.zeros(b.n)
    right = np.zeros(b.n)

    for k in range(-2, beats + 3):  # over-generate so the pre-roll and tail are filled
        t0 = offset + k * period - b.P / SR
        # lub
        lub = lowthump(0.34, 58.0, 44.0, 0.055, attack=0.006) * 1.0
        # dub, a little later and quieter
        dub = np.concatenate([np.zeros(int(0.26 * SR)), lowthump(0.30, 47.0, 36.0, 0.045, attack=0.008) * 0.62])
        mono = np.concatenate([lub, np.zeros(int(0.4 * SR))])
        mono[: len(dub)] += dub
        mono = filt(mono, "lp", 150.0, q=0.8)
        mono = filt(mono, "hp", 28.0, q=0.7)
        start = int(round(t0 * SR)) + b.P
        if start < 0 or start >= b.n:
            continue
        end = min(start + len(mono), b.n)
        left[start:end] += mono[: end - start]
        right[start:end] += mono[: end - start] * 0.98

    # one body-noise tick, reused on every beat so the pattern stays exactly periodic
    tick = noiseburst(0.18, rng, tau=0.03, hp=120.0, lp=700.0, attack=0.004) * 0.05
    for k in range(-2, beats + 3):
        start = int(round((offset + k * period - b.P / SR) * SR)) + b.P
        if start < 0 or start >= b.n:
            continue
        end = min(start + len(tick), b.n)
        left[start:end] += tick[: end - start]
        right[start:end] += tick[: end - start] * 0.95

    # air, tiled from one period so the bed stays exactly periodic
    one = filt(pink(b.N, rng), "lp", 220.0, q=0.7)
    air = np.tile(one / (one.std() + 1e-12), int(np.ceil(b.n / b.N)) + 1)[: b.n] * 0.012
    left += air
    right += np.roll(air, 41)
    return b.finish(left, right, exact=True)


# --------------------------------------------------------------------------
# 3. Sound effects
# --------------------------------------------------------------------------

def _stereo(mono, width_ms=12.0, amount=0.92):
    d = int(width_ms * SR / 1000.0)
    l = mono
    r = np.concatenate([np.zeros(d), mono[:-d]]) * amount if d else mono * amount
    return np.stack([l, r])


def build_boom(rng):
    """Distant firework: a soft launch, a thud, then a long reverb tail."""
    dur = 2.6
    n = int(dur * SR)
    x = np.zeros(n)

    # launch: a short rising whoosh
    ln = int(0.42 * SR)
    w = pink(ln, rng)
    tt = np.arange(ln) / SR
    w = tv_filt(w, "bp", 380.0 * (1500.0 / 380.0) ** (tt / 0.42), q=2.2)
    w *= (tt / 0.42) ** 2
    x[:ln] += 0.30 * w / (np.max(np.abs(w)) + 1e-12)

    # burst at 0.42 s
    at = int(0.42 * SR)
    thud = lowthump(1.5, 105.0, 42.0, 0.26, attack=0.006)
    thud = thud / (np.max(np.abs(thud)) + 1e-12)
    nz = noiseburst(1.5, rng, tau=0.12, hp=70.0, lp=1200.0, attack=0.003)
    crack = noiseburst(0.35, rng, tau=0.02, hp=700.0, lp=4200.0, attack=0.001) * 0.22
    body = thud + 0.42 * nz
    body[: len(crack)] += crack
    body[: len(crack)] = np.clip(body[: len(crack)], -1.6, 1.6)
    body = body / (np.max(np.abs(body)) + 1e-12)
    end = min(at + len(body), n)
    x[at:end] += 1.15 * body[: end - at]

    x = reverb(x, t60=2.5, rng=rng, predelay=0.07, damp=1800.0, brightness=0.16, wet=0.30)
    x = filt(filt(x, "lp", 3600.0, q=0.7), "hp", 34.0, q=0.7)
    fade = int(0.35 * SR)
    x[-fade:] *= np.cos(np.linspace(0, 0.5 * np.pi, fade)) ** 2
    x[: int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))
    return _stereo(x, 18.0)


def build_door(rng):
    """A heavy metal door pushed, latch rattling against its frame."""
    dur = 1.5
    n = int(dur * SR)
    tt = np.arange(n) / SR
    x = np.zeros(n)

    # the push: friction band plus a low panel thump
    fric = pink(n, rng)
    fric = filt(filt(fric, "hp", 240.0), "lp", 1800.0)
    env = np.clip(np.sin(np.pi * np.clip(tt / 0.95, 0, 1)) ** 1.5, 0, 1)
    x += 0.16 * fric * env / (np.std(fric * env) + 1e-12)

    panel = lowthump(0.9, 104.0, 58.0, 0.09, attack=0.008)
    panel = panel / (np.max(np.abs(panel)) + 1e-12)
    x[: len(panel)] += 0.85 * panel
    # the door catching in its frame, a beat after the push
    x[int(0.055 * SR):int(0.055 * SR) + len(panel)] += 0.45 * panel[: n - int(0.055 * SR)]

    # metal rattle: sparse exciter impulses into an inharmonic resonant bank
    partials = ((1380.0, 0.30, 0.09), (2310.0, 0.22, 0.07), (3120.0, 0.18, 0.05),
                (4680.0, 0.12, 0.035), (6210.0, 0.09, 0.025))
    hits = (0.02, 0.09, 0.15, 0.21, 0.30, 0.38, 0.47, 0.55, 0.66, 0.78, 0.95)
    strengths = (1.0, 0.85, 0.9, 0.5, 0.42, 0.30, 0.36, 0.22, 0.18, 0.12, 0.09)
    for i, h in enumerate(hits):
        strength = strengths[i] * rng.uniform(0.75, 1.0)
        start = int(h * SR)
        for f, amp, dec in partials:
            ln = int(dec * 6 * SR)
            if start + ln > n:
                ln = n - start
            if ln <= 0:
                continue
            tl = np.arange(ln) / SR
            x[start:start + ln] += strength * amp * np.sin(TAU * f * tl) * np.exp(-tl / dec)
        # the rattle also excites a noise tick
        tick = noiseburst(0.03, rng, tau=0.006, hp=900.0, lp=7000.0, attack=0.001)
        end = min(start + len(tick), n)
        x[start:end] += 0.30 * strength * tick[: end - start]

    x = reverb(x, t60=0.7, rng=rng, predelay=0.008, damp=3200.0, brightness=0.5, wet=0.30)
    x = filt(filt(x, "lp", 9000.0, q=0.7), "hp", 45.0, q=0.7)
    fade = int(0.05 * SR)
    x[-fade:] *= np.linspace(1, 0, fade)
    x[: int(0.002 * SR)] *= np.linspace(0, 1, int(0.002 * SR))
    return _stereo(x, 9.0)


def build_step(rng):
    """One footstep on concrete: heel contact, grit, a short low knock."""
    dur = 0.32
    n = int(dur * SR)
    x = np.zeros(n)

    heel = noiseburst(dur, rng, tau=0.045, hp=760.0, lp=3400.0, attack=0.004)
    x += 0.85 * heel

    knock = lowthump(0.16, 96.0, 68.0, 0.045, attack=0.003)
    x[: len(knock)] += 0.45 * knock / (np.max(np.abs(knock)) + 1e-12)

    # a small scuff just after the contact
    sc = noiseburst(0.13, rng, tau=0.02, hp=1400.0, lp=5200.0, attack=0.002) * 0.16
    s0 = int(0.055 * SR)
    end = min(s0 + len(sc), n)
    x[s0:end] += sc[: end - s0]

    x = reverb(x, t60=0.26, rng=rng, predelay=0.004, damp=2600.0, brightness=0.4, wet=0.16)
    x = filt(x, "hp", 60.0, q=0.7)
    fade = int(0.02 * SR)
    x[-fade:] *= np.linspace(1, 0, fade)
    x[: int(0.0015 * SR)] *= np.linspace(0, 1, int(0.0015 * SR))
    return _stereo(x, 4.0, 0.97)


def build_machine_stop(rng):
    """Остановка времени: удар, щелчок, и всё, что звучало, съезжает вниз."""
    dur = 3.4
    n = int(dur * SR)
    x = np.zeros(n)

    # удар: низкий толчок и короткий металлический щелчок поверх
    thud = lowthump(1.9, 118.0, 31.0, 0.34, attack=0.004)
    thud = thud / (np.max(np.abs(thud)) + 1e-12)
    hit = noiseburst(1.1, rng, tau=0.05, hp=850.0, lp=5200.0, attack=0.002)
    click = noiseburst(0.06, rng, tau=0.008, hp=4200.0, lp=12000.0, attack=0.0008) * 0.30
    body = thud.copy()
    body[: len(hit)] += 0.45 * hit
    body[: len(click)] += click
    body = body / (np.max(np.abs(body)) + 1e-12)
    x[: len(body)] += body

    # сползание: тон падает на две с половиной октавы и обрывается
    dn = int(1.75 * SR)
    tt = np.arange(dn) / SR
    f = 880.0 * (110.0 / 880.0) ** (tt / 1.75)
    dive = np.sin(TAU * np.cumsum(f) / SR)
    dive *= np.exp(-tt / 1.15) * (1.0 - np.exp(-tt / 0.02))
    cut = int(0.03 * SR)
    dive[-cut:] *= np.linspace(1.0, 0.0, cut)
    x[:dn] += 0.55 * dive / (np.max(np.abs(dive)) + 1e-12)

    x = reverb(x, t60=3.0, rng=rng, predelay=0.02, damp=2200.0, brightness=0.22, wet=0.34)
    x = filt(filt(x, "lp", 6500.0, q=0.7), "hp", 30.0, q=0.7)
    fade = int(0.5 * SR)
    x[-fade:] *= np.cos(np.linspace(0, 0.5 * np.pi, fade)) ** 2
    x[: int(0.003 * SR)] *= np.linspace(0, 1, int(0.003 * SR))
    return _stereo(x, 12.0)


def build_buzz(rng):
    """A fluorescent tube struggling: mains harmonics, a buzz band, a flicker gate."""
    dur = 1.0
    n = int(dur * SR)
    t = np.arange(n) / SR

    hum = np.zeros(n)
    for f, amp in ((100.0, 0.5), (200.0, 0.30), (300.0, 0.14), (400.0, 0.07), (600.0, 0.03)):
        hum += amp * np.sin(TAU * f * t + rng.uniform(0, TAU))
    hum *= 0.88 + 0.12 * np.sin(TAU * 1.5 * t)

    buzz = pink(n, rng)
    buzz = filt(filt(buzz, "bp", 3400.0, q=5.0), "hp", 1800.0)
    buzz = buzz / (np.std(buzz) + 1e-12)
    buzz *= 0.36 + 0.18 * np.sin(TAU * 7.0 * t + 1.0)

    # flicker: a few dips, each a raised cosine, fast to fall and slow to recover
    gate = np.ones(n)
    for centre, width, depth in ((0.14, 0.055, 0.85), (0.31, 0.030, 0.55),
                                 (0.46, 0.085, 0.95), (0.58, 0.022, 0.40),
                                 (0.74, 0.045, 0.75), (0.88, 0.070, 0.90)):
        lo = int((centre - width) * SR)
        hi = int((centre + width * 2.5) * SR)   # asymmetric: slow recovery
        lo, hi = max(lo, 0), min(hi, n)
        if hi <= lo:
            continue
        seg = np.linspace(0.0, 1.0, hi - lo)
        dip = np.where(seg < 0.35,
                       0.5 * (1 - np.cos(np.pi * seg / 0.35)),
                       0.5 * (1 + np.cos(np.pi * (seg - 0.35) / 0.65)))
        gate[lo:hi] *= 1.0 - depth * dip

    x = (hum * 0.55 + buzz * 0.45) * gate
    x = filt(x, "hp", 70.0, q=0.7)
    fade = int(0.02 * SR)
    x[-fade:] *= np.linspace(1, 0, fade)
    x[: int(0.008 * SR)] *= np.linspace(0, 1, int(0.008 * SR))
    return _stereo(x, 3.0, 0.99)


# --------------------------------------------------------------------------
# 4. Render, normalise, encode, measure
# --------------------------------------------------------------------------

BUILDERS = {
    "night.ogg": (build_night, -24.0),
    "festival.ogg": (build_festival, -24.0),
    "tension.ogg": (build_tension, -24.0),
    "dawn.ogg": (build_dawn, -24.5),
    "heart.ogg": (build_heart, -26.0),
    "rain.ogg": (build_rain, -26.0),
    "hum.ogg": (build_hum, -26.5),
    "impact.ogg": (build_rt_impact, -16.0),
    "radio.ogg": (build_radio, -20.0),
    "service.ogg": (build_service, -27.0),
    "tokens.ogg": (build_tokens, -19.0),
    "paywall.ogg": (build_paywall, -17.0),
    "boom.ogg": (build_boom, -22.5),
    "machine_stop.ogg": (build_machine_stop, -15.0),
    "door.ogg": (build_door, -23.0),
    "step.ogg": (build_step, -21.5),
    "buzz.ogg": (build_buzz, -24.0),
}
LOOPING = {"night.ogg", "festival.ogg", "tension.ogg", "dawn.ogg", "heart.ogg",
           "rain.ogg", "service.ogg", "hum.ogg"}
# ebur128 integrates over 400 ms blocks, so an event shorter than one block has no
# integrated value; step.ogg is levelled by its momentary maximum instead.
build_mode = {"step.ogg": "momentary"}


def write_wav(path, x, sr=SR):
    """24-bit PCM stereo WAV, so the encoder gets a clean integer source."""
    data = np.asarray(x, dtype=np.float64).T
    data = np.clip(data, -1.0, 1.0)
    ints = np.round(data * (2 ** 23 - 1)).astype(np.int32)
    raw = ints.reshape(-1).astype("<i4").view(np.uint8).reshape(-1, 4)[:, :3].tobytes()
    nframes = data.shape[0]
    hdr = b"RIFF" + struct.pack("<I", 36 + len(raw)) + b"WAVE"
    hdr += b"fmt " + struct.pack("<IHHIIHH", 16, 1, 2, sr, sr * 6, 6, 24)
    hdr += b"data" + struct.pack("<I", len(raw))
    path.write_bytes(hdr + raw)
    return nframes


def measure(path):
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
         "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True).stderr
    i = re.findall(r"^\s*I:\s*(-?[\d.]+|-inf|nan)\s*LUFS", out, re.M)
    p = re.findall(r"^\s*Peak:\s*(-?[\d.]+|-inf|nan)\s*dBFS", out, re.M)
    m = re.findall(r"\bM:\s*(-?[\d.]+|-inf)", out)
    lufs = float(i[-1]) if i else float("nan")
    tp = float(p[-1]) if p else float("nan")
    vals = [float(v) for v in m if v not in ("-inf", "nan")]
    mmax = max(vals) if vals else float("nan")
    return lufs, tp, mmax


def apply_gain(wav, db):
    tmp = wav.with_suffix(".gain.wav")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(wav),
                    "-af", f"volume={db:.3f}dB", "-c:a", "pcm_s24le", str(tmp)], check=True)
    tmp.replace(wav)


def momentary_max(path):
    """Max 400 ms momentary loudness. ebur128 cannot report an integrated value
    for events shorter than one block, so short files are measured inside a
    window that contains the whole event plus enough silence to fill a block."""
    with_wav = TMP / (Path(path).stem + "_m.wav")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(path),
                    "-af", "adelay=160|160,apad=whole_dur=0.95", "-c:a", "pcm_s24le", str(with_wav)],
                   check=True)
    _, _, mmax = measure(with_wav)
    return mmax


def encode(wav, ogg):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(wav),
                    "-c:a", "libvorbis", "-q:a", "5", "-ar", str(SR), "-ac", "2",
                    "-map_metadata", "-1", str(ogg)], check=True)


def normalise(wav, ogg, target, mode="integrated"):
    """Set the level on the WAV, encode, then measure the OGG and correct it:
    Vorbis is lossy, so the encoded true peak is not identical to the WAV's."""
    for attempt in range(3):
        if mode == "momentary":
            cur = momentary_max(wav)
            db = target - cur if not math.isnan(cur) else 0.0
        else:
            cur, tp, _ = measure(wav)
            db = target - cur if not math.isnan(cur) else 0.0
            if tp + db > TP_CEIL:
                db = TP_CEIL - tp
        if abs(db) > 0.05:
            apply_gain(wav, db)
        encode(wav, ogg)
        lufs, tp, _ = measure(ogg)
        over = tp - TP_CEIL
        off = (target - momentary_max(ogg)) if mode == "momentary" else (target - lufs)
        if over <= 0.05 and abs(off) <= 0.35:
            break
        if over > 0.05:                      # encoded peaks too hot: only pull down
            apply_gain(wav, -over - 0.1)
        elif abs(off) > 0.35:
            apply_gain(wav, off)
        encode(wav, ogg)
    return measure(ogg)[:2]


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0",
         "-show_entries", "stream=codec_name,channels,sample_rate:format=duration,size",
         "-of", "json", str(path)], capture_output=True, text=True).stdout
    j = json.loads(out)
    s = j["streams"][0]
    return (float(j["format"]["duration"]), int(s["channels"]),
            int(s["sample_rate"]), int(j["format"]["size"]), s["codec_name"])


def seam_metrics(path):
    """Read the encoded file back and test the wrap point on the decoded signal."""
    wav = TMP / (Path(path).stem + "_check.wav")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(path),
                    str(wav)], check=True)
    import wave as _wave
    with _wave.open(str(wav)) as w:
        frames = w.readframes(w.getnframes())
    a = np.frombuffer(frames, dtype="<i2").astype(np.float64) / 32768.0
    x = a.reshape(-1, 2)
    head, tail = x[:1024], x[-1024:]
    d = np.abs(head - tail)
    seam_step = float(np.max(np.abs(x[0] - x[-1])))
    dd = np.abs(np.diff(x, axis=0)).max(axis=1)
    p999 = float(np.percentile(dd, 99.9))
    dc = float(np.abs(x.mean(axis=0)).max())

    # Click test: a discontinuity at the wrap point would appear as a burst of
    # broadband energy there. Take the 8 kHz-and-up residual, filtering a copy of
    # the tail first so the measurement filter is warm and contributes nothing.
    mono = x.mean(axis=1)
    warm_n = 8192
    warm = np.concatenate([mono[-warm_n:], mono, mono[:warm_n]])
    hf = filt(warm, "hp", 8000.0, q=0.7)[warm_n:warm_n + len(mono)]
    blk = 512
    wins = np.array([np.sqrt(np.mean(hf[i:i + blk] ** 2)) for i in range(0, len(hf) - blk, blk)])
    seam_hf = float(np.sqrt(np.mean(np.concatenate([hf[-blk:], hf[:blk]]) ** 2)))
    return dict(head_tail_max=float(d.max()), head_tail_rms=float(np.sqrt(np.mean(d ** 2))),
                head_rms=float(np.sqrt(np.mean(head ** 2))),
                tail_rms=float(np.sqrt(np.mean(tail ** 2))),
                seam_step=seam_step, d_p999=p999, dc=dc,
                seam_hf=seam_hf, hf_med=float(np.median(wins)),
                hf_p99=float(np.percentile(wins, 99)), hf_max=float(wins.max()))


def build_all():
    OUT.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    rows = []
    for name, (fn, target) in BUILDERS.items():
        seed = 20261127 + zlib.crc32(name.encode()) % 100000  # stable across runs
        rng = np.random.default_rng(seed)
        stereo = fn(rng)
        wav = TMP / (Path(name).stem + ".wav")
        write_wav(wav, stereo)
        ogg = OUT / name
        mode = build_mode.get(name, "integrated")
        lufs, tp = normalise(wav, ogg, target, mode)
        rows.append((name, ogg, lufs, tp))
        print(f"built {name}", flush=True)
    return rows


def report():
    TMP.mkdir(parents=True, exist_ok=True)
    print("\n| file | duration | ch | sr | size | LUFS | true peak |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    for name in BUILDERS:
        p = OUT / name
        if not p.exists():
            print(f"| {name} | missing | | | | | |")
            continue
        dur, ch, sr, size, _ = probe(p)
        lufs, tp, mmax = measure(p)
        if lufs <= -69:                      # shorter than one ebur128 block
            lufs_s = f"n/a, momentary {momentary_max(p):.1f}"
            m_s = ""
        else:
            lufs_s = f"{lufs:.1f}"
            m_s = "" if math.isnan(mmax) else f" (M max {mmax:.1f})"
        print(f"| {name} | {dur:.2f} s | {ch} | {sr} | {size/1024:.0f} KiB | "
              f"{lufs_s}{m_s} | {tp:.1f} dBFS |")

    print("\nLoop seam (decoded, 1024-sample head vs tail):")
    for name in BUILDERS:
        if name not in LOOPING:
            continue
        p = OUT / name
        m = seam_metrics(p)
        print(f"| {name} | first/last 1024: rms {m['head_rms']:.4f} vs {m['tail_rms']:.4f}, "
              f"|diff| max {m['head_tail_max']:.4f} rms {m['head_tail_rms']:.4f} | "
              f"seam step {m['seam_step']:.4f} = {m['seam_step']/m['d_p999']:.2f} x p99.9|diff| "
              f"({m['d_p999']:.4f}) | 8k+ burst {20*math.log10(m['seam_hf']+1e-12):.1f} dBFS "
              f"(median {20*math.log10(m['hf_med']+1e-12):.1f}, max {20*math.log10(m['hf_max']+1e-12):.1f}) | "
              f"DC {20*math.log10(m['dc']+1e-12):.1f} dBFS |")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args()
    if not args.report:
        build_all()
    report()
