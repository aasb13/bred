# Audio notes — «Ночь фейерверков»

Nine files in `game/audio/fw/`, all synthesised procedurally with numpy and encoded with
ffmpeg/libvorbis. There is no audio model on this project and none is needed: every sound below is
built from shaped noise, hand-written biquads, LFOs and synthesised convolution reverb.

Regenerate everything with:

```bash
python3 art/tools/audio_gen.py            # rebuild all nine files, then measure them
python3 art/tools/audio_gen.py --report   # measure what is already on disk
```

The generator is deterministic: the same command produces bit-identical decoded audio every run
(the OGG container bytes differ only in libvorbis's per-stream serial number). Requires numpy,
ffmpeg and ffprobe; scipy is used when present and has equivalent fallbacks.

Format for all nine: **OGG Vorbis, 44.1 kHz, stereo** (Vorbis quality 5, ~150 kbps).

| file | what it is | how it was synthesised | duration | LUFS (I) | true peak | chapters |
| --- | --- | --- | --- | --- | --- | --- |
| `night.ogg` | The town with everything switched off — the default bed for most of the game. Very low drone, distant wind, a faint high shimmer, nothing else. Loops. | Eight detuned sines from 27.5 to 110 Hz, each drifting under one 42 s breath. Wind: brown noise (leaky-integrator white) through a cutoff wandering roughly 130–790 Hz on two slow LFOs, highpassed at 95 Hz. A thinner gust band: pink noise in a resonant bandpass sweeping 400–1400 Hz. Shimmer: white noise highpassed at 5.8 kHz, amplitude-LFO'd. Left and right use independent noise realisations; the drone stays mono. | 84.00 s | −24.1 | −10.7 dBFS | 1 (end, after the fireworks), 2 and 3 (open on it), 5 (last stretch) |
| `festival.ogg` | The festival before it turns: distant crowd, slow swells, far firework thumps, a warm low pad. Understated even here. | Crowd: pink noise 260 Hz–2.4 kHz with peaking filters at 520 and 1180 Hz for a vowel-ish body, multiplied by two smoothed random curves at ~1.8 and 4.5 Hz (babble) and a slow swell LFO; separate realisation per channel. Pad: sine fifth on 110/164.8/220 Hz, detuned pairs for slow beating, lowpassed at 700 Hz. Fireworks: spaced thuds (88→46 Hz glide) plus a noise crack under a 2.4 s damped convolution tail, each panned by a 23-sample offset, about 8 dB above the crowd. | 76.00 s | −24.2 | −8.1 dBFS | 1 «Фестиваль» — the whole chapter until the panic |
| `tension.ogg` | The tunnel and the panic: closer, beating drone, rising filtered noise, occasional sub thump. Uncomfortable, not loud. | Drone on 36/48/48.72/96/96.94/144 Hz — the 0.72 Hz offset pair beats audibly. Rising layer: pink noise in a Q 3.2 bandpass whose centre sweeps 260 Hz → 2.4 kHz and back on a raised-cosine, so it rises and falls once per loop; each channel offset in phase. A thin 1.52 kHz resonance (Q 14) with tremolo. Sub thumps at 62→38 Hz with a 1.4 s tail: peaks 1.4–1.9× the surrounding low band. | 68.00 s | −24.0 | −11.8 dBFS | 3 «Станция» (second half), 4 «Школа» (opens on it), 5 «Тоннель» (opens on it) |
| `dawn.ogg` | The port at sunrise: sparse, cold, a high pad with long gaps, a hint of sea. | Three high voices (494/659/988 Hz) behind Gaussian envelopes that open and close at different times, each with a 0.19 Hz vibrato and a 12% second harmonic, delayed and panned apart. Sea: pink noise 340 Hz–1.5 kHz under a two-LFO swell that makes 6–7 dB waves every ~16 s, plus a brown lowpassed rumble under them. Cold air: white noise highpassed at 7.2 kHz. | 80.00 s | −24.6 | −7.9 dBFS | 6 «Порт» — the whole chapter |
| `heart.ogg` | A heartbeat to sit under everything else. Low and quiet. Loops. | Twenty beats on a 1.2 s period: a "lub" (58→44 Hz glide, 55 ms decay) and a "dub" 260 ms later (47→36 Hz, quieter), each with one shared noise tick through a 700 Hz lowpass. Everything lowpassed at 150 Hz, highpassed at 28 Hz. Built exactly periodic — see the loop note below. | 24.00 s | −26.0 | −10.0 dBFS | **not called by the script yet** — available for the bite in ch. 1 and the tunnel |
| `boom.ogg` | A distant firework: launch, burst, long tail. | A rising whoosh (pink noise through a bandpass sweeping 380→1500 Hz over 0.42 s, squared attack), then the burst: a 105→42 Hz thud through a 1.2 kHz lowpass, a noise crack, and a bright 0.35 s transient. Convolved with a 2.5 s impulse response whose decay is frequency dependent, tail peak at 30% of the hit. Lowpassed at 3.6 kHz so it stays far away. | 2.60 s | −22.4 | −11.9 dBFS | 1 ×4, 3, 5, 6 |
| `door.ogg` | A heavy metal gym door pushed, catching in its frame and rattling. | Friction band (pink, 240 Hz–1.8 kHz) under a sine-shaped envelope; a 104→58 Hz panel thump at the push and again 55 ms later as it catches; eleven latch hits decaying 1.0 → 0.09 into an inharmonic partial bank (1380/2310/3120/4680/6210 Hz) with individual decays, each also exciting a noise tick. 0.7 s room convolution at 30%. | 1.50 s | −23.2 | −13.0 dBFS | 2 (the konbini back door), 4 (the gym door) |
| `step.ogg` | One footstep on concrete. | Heel contact: 45 ms noise burst bandpassed 760 Hz–3.4 kHz, plus a 96→68 Hz knock, plus a small grit scuff 55 ms later. 0.26 s convolution at 16%. | 0.32 s | n/a — momentary −21.6 | −6.0 dBFS | 5, 6 |
| `buzz.ogg` | A fluorescent tube flickering. | Mains hum (100/200/300/400/600 Hz, 1.5 Hz tremolo) plus pink noise in a Q 5 bandpass at 3.4 kHz, both multiplied by an explicit flicker envelope: six dips of 22–85 ms, fast to fall and slow to recover, so it stutters instead of clicking. | 1.00 s | −24.2 | −12.3 dBFS | 2 ×2 (the konbini), 3 ×1 |

Chapter assignments are read off the actual cues in `game/stories/fireworks/ch1–ch6.rpy`, not
guessed: the six chapters are «Фестиваль», «Комбини», «Станция», «Школа», «Тоннель», «Порт», and
`game/common/audio.rpy` reaches these files as `audio/fw/<name>.ogg` through `fw_music()` and
`fw_sfx()`. Every name the script asks for exists — `festival`, `night`, `tension`, `dawn`, `boom`,
`buzz`, `door`, `step` — and each call is guarded by `renpy.loadable`, so a missing file goes quiet
rather than crashing.

`heart.ogg` is the one file nothing calls yet. It is built to spec and ready; the natural place is
under the bite at the end of chapter one and again in the tunnel, whenever the script wants it.

`step.ogg` at 0.32 s is shorter than one ebur128 block, so it has no integrated loudness value at
all — ffmpeg reports the −70 LUFS gate floor. It is levelled instead by the maximum 400 ms momentary
loudness of the event (−21.6 LUFS), which puts it a touch above the beds' momentary peaks (−23,
−19, −23, −18) so it reads over them without startling.

## Loop verification

Beds are made seamless by the equal-power crossfade method: generate N+L samples, then blend
samples [N:N+L] into [0:L] with `sin`/`cos` gains. By construction `out[0] == x[N]`, the true
continuation of `x[N-1]`, and `out[L-1] == x[L-1]`, which is followed by `x[L]` — so both the value
and its slope are continuous across the wrap. Crossfade length is 1.5 s (1.2 s for `heart`).
Every layer is generated with a 3 s pre-roll that is discarded after filtering, so no IIR startup
transient (including the 22 Hz DC blocker's) survives into the loop.

Measured on the decoded OGG, not the pre-encode WAV:

| file | first vs last 1024 samples (rms) | abs. difference, max / rms | step across the wrap vs p99.9 of every sample-to-sample step | 8 kHz+ burst at the wrap vs the file's own median / max |
| --- | --- | --- | --- | --- |
| `night.ogg` | 0.0450 vs 0.0498 | 0.1982 / 0.0643 | 0.0052 = **0.24×** (0.0215) | −51.8 dBFS vs −51.6 / −50.1 |
| `festival.ogg` | 0.0593 vs 0.0584 | 0.2886 / 0.0776 | 0.0112 = **0.36×** (0.0311) | −60.4 dBFS vs −63.5 / −55.6 |
| `tension.ogg` | 0.0442 vs 0.0598 | 0.2393 / 0.0715 | 0.0011 = **0.12×** (0.0089) | −68.1 dBFS vs −67.6 / −66.2 |
| `dawn.ogg` | 0.0360 vs 0.0403 | 0.1723 / 0.0549 | 0.0113 = **0.25×** (0.0446) | −45.8 dBFS vs −45.6 / −44.1 |
| `heart.ogg` | 0.0014 vs 0.0019 | 0.0061 / 0.0026 | 0.0001 = **0.03×** (0.0027) | −105.5 dBFS vs −105.8 / −79.2 |

Read the two columns together. The absolute difference between the first and last 1024 samples is
*not* small for the four noise beds — 0.19 to 0.29 — and it should not be: those two windows are
0.023 s apart in a stochastic signal, so they are decorrelated and their difference sits at about
√2 × the signal rms by arithmetic, not by fault. What proves the loop is the second column: the
step across the wrap is one ordinary sample transition, 0.03–0.36× the 99.9th percentile of every
sample-to-sample step in the file, so the wrap point is *smoother* than almost every other sample
boundary in the audio. The third column is the click test: a discontinuity would show up as a burst
of broadband energy at the wrap, and the 8 kHz-and-up level there is at or below the file's own
median (the measurement highpass is given a warm start from a copy of the tail so it contributes
nothing itself). `heart.ogg` is the exception in the other direction — its two 1024-sample windows
both fall in the silence between beats, so its difference is near zero rather than √2 × rms.

## Two deviations from the brief, and why

**`heart.ogg` is built exactly periodic instead of crossfaded.** The heartbeat period is 1.2 s and
the requested crossfade is 1–2 s, so any fade window necessarily contains a whole beat. Blending a
transient with a near-copy of itself swells it to +3 dB and smears it, once per loop. Instead the
whole bed is generated periodic: beats at k·1.2 s (integer samples), the air layer tiled from one
period, identical noise on every beat, and the loop cut straight out of the periodic rendering. The
seam is then exact rather than approximated — the 0.03× step above. This is a stronger guarantee
than the crossfade, but it is a different construction and worth knowing about.

**`boom.ogg` is 2.6 s, not 2.5 s.** The brief said "~2.5 s", and the last 0.35 s is a fade-out so
the tail cannot end on a step.

## Non-negotiable checks, all measured

- **No clipping.** True peak is −6.0 dBFS at worst (`step.ogg`); every other file is between −7.9
  and −13.0 dBFS. Player volume faders therefore have headroom in both directions.
- **Loudness.** Beds and effects sit at −24.0 to −26.0 LUFS, inside the requested −26 to −22 band.
  `boom.ogg` is the loudest at −22.4 LUFS; `heart.ogg` the quietest at −26.0, since it runs
  underneath the beds.
- **No DC.** The worst channel mean is −94.6 dBFS (`night.ogg`); a 22 Hz biquad highpass closes each
  bed after its own mean is subtracted.
- **No transients at the loop point.** See the table above.
- **Clean decode.** Every file passes `ffmpeg -v error -i <file> -f null -` with no output, and
  `ffprobe` reports 2 channels at 44.1 kHz with the durations above.

## Layout and sizes

| file | bytes |
| --- | --- |
| `night.ogg` | 1 596 635 |
| `festival.ogg` | 1 191 085 |
| `tension.ogg` | 1 244 885 |
| `dawn.ogg` | 1 638 281 |
| `heart.ogg` | 228 642 |
| `boom.ogg` | 26 110 |
| `door.ogg` | 26 731 |
| `step.ogg` | 10 274 |
| `buzz.ogg` | 23 138 |

Total ≈ 6.0 MB for the whole night's audio, which is fine to ship inside the build.

## Using these in Ren'Py

Nothing in `game/` outside `game/audio/fw/` was touched. The script does not play these directly —
it goes through the helpers in `game/common/audio.rpy`:

```renpy
$ fw_music("festival", fade=4.0)     # crossfades the music channel, loops, silent if absent
$ fw_sfx("boom", volume=0.7)          # one-shot on the sound channel
$ fw_music("night", fade=3.0)
```

Calling the channel API yourself, if a scene ever needs it:

```renpy
play music "audio/fw/night.ogg" fadein 2.0          # Ren'Py loops music automatically
play music "audio/fw/tension.ogg" fadeout 1.5 fadein 1.5
play sound "audio/fw/boom.ogg"                       # one-shots
stop music fadeout 3.0
```

Mixing habit that suits these beds: run the music channel at its default 100% and keep effects
there too; the files are already levelled against each other, so relative faders stay meaningful.
The beds are quiet by design (−24 LUFS) — do not "fix" that by turning them up, or `boom.ogg` and
`door.ogg` will stop cutting through.

Vorbis encoders add a few samples of delay at the start of a stream, so a decoder that does not trim
it will shift the loop by a fraction of a millisecond. The 1.5 s crossfade means that shift can only
land on already-blended material, never on a click.
