# Audio credits — sourced music

The novel's four music beds are **sourced**, not generated, and so is every
effect this project ships: a hand-written noise burst cannot pass for a crate
hitting concrete, so effects are downloaded exactly like the beds, and every
source is recorded here. The first novel's effects predate this rule and are the
one thing on disk not listed below.

This is a deliberate exception to "everything is made by AI" (§1 of AGENTS.md). There is no audio
model on this machine, and a procedural noise bed under a slow visual novel reads as static rather
than as music. Every track below is public-domain or attribution-licensed, downloaded once, and
committed to the repository, so the build still runs fully offline.

| file | title | author | licence | source |
| --- | --- | --- | --- | --- |
| `festival.ogg` | Hot Springs Town | Kistol | **CC0 1.0** | <https://opengameart.org/content/hot-springs-town> |
| `night.ogg` | Oriental Somber | Tozan | **CC0 1.0** | <https://opengameart.org/content/oriental-somber> |
| `tension.ogg` | Ancient caverns (horror ambient loop) | congusbongus | **CC0 1.0** | <https://opengameart.org/content/ancient-caverns-horror-ambient-loop> |
| `dawn.ogg` | Kawarayu | Yubatake | **CC BY 4.0** | <https://opengameart.org/content/kawarayu> |

The container has its own four-track score. Which one plays depends on what the machine is doing,
not on a timer — the mapping lives in `MACHINE_MOODS` in `game/shell/machine.rpy`.

| file | title | author | licence | plays when |
| --- | --- | --- | --- | --- |
| `machine_power.ogg` | Claimed by the Void | (OpenGameArt) | **CC0** | the machine shows its own scale, at first boot |
| `machine_awe.ogg` | Ghosts in the Machine | Ruskerdax | **CC0** | you are made to feel small; the corridors |
| `machine_awe_deep.ogg` | Deep Space Array | (OpenGameArt) | **CC0** | same, colder and quieter; waking up |
| `machine_calm.ogg` | Endless Void | (OpenGameArt) | **CC0** | the menu, and any moment it is simply present |

A synthesised machine theme was built first (`machine_theme.py`, now deleted) and rejected: 97% of
its energy sat below 60 Hz and the remainder was harsh in the upper mids. Recorded here so nobody
rebuilds it.

## What was done to them

`art/tools/music_prep.py`, one command per track, and it is reproducible:

1. **Loudness** — a single linear gain so the track keeps its own dynamics, targeting
   **−21 LUFS integrated** with the true peak held at or under −3 dBFS. These play under dialogue,
   so they sit lower than a music release would. When a linear gain would break the peak ceiling the
   gain used to be *backed off* instead, which silently shipped dense material 4 dB soft; now a
   look-ahead limiter catches the peaks and the target is actually reached. `music_prep.py gain`
   re-levels a bed that is already looped without touching its seam.
2. **Loop seam** — the last two seconds are folded into the first two with an equal-power
   (`acrossfade`, `qsin`) crossfade and the file is cut so it loops with no click. A composed track
   almost never loops cleanly end to end, and a click is the one defect a player notices instantly
   in a quiet scene.
3. **Encode** — OGG Vorbis, 44.1 kHz stereo, `-q:a 5`.

The file level is only half of the playback level: the game plays the music channel at **0.50** of
the file in every novel (`fw_music`, `tk_music`, `rt_music`, `yan_music`), so a −21 LUFS bed reaches the
player around −27 LUFS, a few dB under dialogue. Novels that played their beds at 0.34–0.42 were
measured at −34 LUFS and could not be heard at all; that inconsistency, not missing files, was why
«Тёплый контур» seemed to have no music.

Measured after processing:

| file | length | LUFS in | gain | LUFS out | true peak | seam ÷ average sample step |
| --- | --- | --- | --- | --- | --- | --- |
| `machine_power.ogg` | 193.0 s | −9.9 | −11.1 dB | −21.0 | −10.3 dBFS | 0.01 |
| `machine_calm.ogg` | 327.2 s | −18.1 | −2.9 dB | −21.1 | −3.5 dBFS | 0.00 |
| `machine_awe.ogg` | 262.2 s | −21.7 | +0.1 dB | −21.6 | −3.1 dBFS | 0.00 |
| `machine_awe_deep.ogg` | 101.8 s | −25.4 | +4.4 dB | −21.2 | −5.4 dBFS | 0.24 |
| `festival.ogg` | 158.0 s | −15.9 | −5.1 dB | −20.9 | −7.1 dBFS | 0.58 |
| `night.ogg` | 277.2 s | −31.2 | +10.2 dB | −21.1 | −7.6 dBFS | 0.00 |
| `tension.ogg` | 134.3 s | −13.6 | −7.4 dB | −21.0 | −7.2 dBFS | 0.11 |
| `dawn.ogg` | 290.7 s | −14.7 | −6.3 dB | −21.0 | −6.4 dBFS | 0.00 |

A seam ratio below 1.0 means the step across the loop point is smaller than a typical sample-to-sample
step in the music itself — i.e. inaudible. All four are.

## Attribution

Three of the four are CC0, which requires nothing. `dawn.ogg` is **CC BY 4.0** and requires credit,
which the game gives on its credits screen and here:

> "Kawarayu" by Yubatake, licensed under CC BY 4.0, from OpenGameArt.org. Looped and loudness-normalised.

If this novel is ever distributed, that credit must ship with it, in the game and in the store page.

## Novel #2 — «Тёплый контур»

This one ran on two beds, both of which were raw downloads that never went through
`music_prep.py`: 6 dB under the rest of the series, with no licence recorded anywhere. Chapter one
had no music at all, and six files took turns between two tracks. Five beds now cover it, all CC0,
all prepped by the same command as everything else.

| file | title | author | licence | source | plays when |
| --- | --- | --- | --- | --- | --- |
| `downpour.ogg` | rain and thunders | kindland | **CC0** | <https://opengameart.org/content/rain-and-thunders> | the room over the shop, the night, the prologue |
| `app.ogg` | Ai Contact | of far different nature | **CC0** | <https://opengameart.org/content/ai-contact> | the app speaks: cold, synthetic, polite |
| `warm.ogg` | Chill lofi inspired | omfgdude | **CC0** | <https://opengameart.org/content/chill-lofi-inspired> | the girl answers; chapters two and four of every route |
| `cold.ogg` | Insistent: background loop | yd | **CC0** | <https://opengameart.org/content/insistent-background-loop> | the journal, the last payment, the tariff |
| `end.ogg` | Next to You | joth | **CC0** | <https://opengameart.org/content/next-to-you> | the morning after the app is closed |

`downpour.ogg` runs a six-second crossfade rather than the usual two: its seam ratio at two seconds was
2.9, and at six it is 1.1 — the loop point is as smooth as the rain itself. `app.ogg` is 53 s,
the shortest bed in the series, but it only ever plays under two or three screens of the app talking.

Measured:

| file | length | LUFS in | gain | LUFS out | true peak | seam ÷ average sample step |
| --- | --- | --- | --- | --- | --- | --- |
| `downpour.ogg` | 272.8 s | −20.4 | −0.6 dB | −21.2 | −2.8 dBFS | 1.10 |
| `app.ogg` | 53.5 s | −9.1 | −11.9 dB | −21.1 | −11.0 dBFS | 0.42 |
| `warm.ogg` | 122.1 s | −22.1 | +1.1 dB | −21.1 | −3.7 dBFS | 0.00 |
| `cold.ogg` | 125.7 s | −19.5 | −1.5 dB | −21.0 | −7.1 dBFS | 0.07 |
| `end.ogg` | 80.5 s | −22.9 | +1.9 dB | −21.0 | −5.2 dBFS | 0.69 |

## Novel #3 — «Рацион»

The freighter had one sound and no music: `hum.ogg`, the drive drone, which is a hull noise rather
than a score. Three beds were sourced for the three movements of the story — the working ship, the
severed ship, and the counting of air. All three are CC0, so nothing here needs a credit the game
cannot give, but they are recorded all the same.

| file | title | author | licence | source | plays when |
| --- | --- | --- | --- | --- | --- |
| `hull.ogg` | Harmony in the Mists | Tsorthan Grove | **CC0** | <https://opengameart.org/content/harmony-in-the-mists> | the dock, the galley, the routine watches |
| `adrift.ogg` | Another space background track | yd | **CC0** | <https://opengameart.org/content/another-space-background-track> | after the stern is gone; chapters four and five |
| `air.ogg` | Contemplation | Joth | **CC0** | <https://opengameart.org/content/contemplation-0> | the last chapter, under the air count |

`hum.ogg` is synthesised, not sourced, and now runs on its own `ambient` channel so a bed can play
over it; a drive that only ever sounds when no music is playing is not a ship, it is a music cue.

Prepared with the same command and the numbers `music_prep.py` reports:

| file | length | LUFS in | gain | LUFS out | true peak | seam ÷ average sample step |
| --- | --- | --- | --- | --- | --- | --- |
| `hull.ogg` | 151.6 s | −16.5 | −4.5 dB | −21.0 | −7.5 dBFS | 0.93 |
| `adrift.ogg` | 132.4 s | — | +3.8 dB | −21.1 | −3.5 dBFS | 0.03 |
| `air.ogg` | 116.0 s | −26.8 | +5.8 dB | −21.0 | −6.0 dBFS | 0.52 |

`adrift.ogg` (first shipped as `drift.ogg`) first landed at −24.8 LUFS because its peak sat at −2.9 dBFS and the gain was backed
off to protect it; at 0.34 in the script it reached the player at −34 LUFS, which is silence. It was
re-levelled with `music_prep.py gain`, so its seam is untouched, and every novel now plays beds at
0.50.

The `--fade` flag the script documents was never parsed — it always used two seconds. Fixed while
preparing `air.ogg`, whose two-second seam clicked (ratio 3.8); four seconds brings it to 0.52.

## Novel #3 — effect set

The prologue and the four days after it had beds and a voice, but nothing that
touches anything: no crate, no hatch, no boots on grating, no stones on the slope.
Six effects were downloaded — three CC0, three CC BY 3.0 — and committed to the
repository. Nothing here is synthesised, and nothing needs the network at runtime.

| file | uses | title | author | licence | source |
| --- | --- | --- | --- | --- | --- |
| `crate.ogg` | a crate set down on the quay, a pallet landing in the hold | 100 CC0 SFX #2 (metal) | rubberduck | **CC0 1.0** | <https://opengameart.org/content/100-cc0-sfx-2> |
| `hatch.ogg` | the lock taking, a heavy door pulled shut | 100 CC0 SFX #2 (door) | rubberduck | **CC0 1.0** | <https://opengameart.org/content/100-cc0-sfx-2> |
| `rockfall.ogg` | the hit in chapter three, stones down the slope | 100 CC0 SFX #2 (stones) | rubberduck | **CC0 1.0** | <https://opengameart.org/content/100-cc0-sfx-2> |
| `boots.ogg` | Tass walking the strip, three minutes of corridor in chapter four | Footsteps on different surfaces (metal) | congusbongus | **CC BY 3.0** | <https://opengameart.org/content/footsteps-on-different-surfaces> |
| `engine.ogg` | the drive fought with under the ship, the third attempt that catches | Engine Sound | kurt | **CC BY 3.0** | <https://opengameart.org/content/engine-sound> |
| `alarm.ogg` | the station alarm in chapter five | Short alarm | yd | **CC0 1.0** | <https://opengameart.org/content/short-alarm> |

The two attribution-licensed files must keep their credit wherever the game ships:

> "Footsteps on different surfaces" (metal) by congusbongus, licensed under CC BY 3.0, from
> OpenGameArt.org; derived from "boots on aluminum ladder 01" by Eelke (Freesound #462598).
>
> "Engine Sound" by kurt, licensed under CC BY 3.0, from OpenGameArt.org.

The engine loop is 23 s and is played as one shot under the loading scene, so it
does not need a seam; the other five are under a second and are played from
`rt_sfx()` in `game/stories/ration/scope.rpy`.

## Novel #4 — «Нож»

Five beds and six effects, all **CC0 1.0**, all downloaded once from OpenGameArt and committed, so
the build still makes no request. The beds are prepared by `art/tools/music_prep.py` (loop seam,
then one loudness target of −21 LUFS); the effects are levelled to −18 LUFS and cut short with
ffmpeg, because a one-shot does not need a seam and does need to be audible.

| file | use | title | author | licence | source |
| --- | --- | --- | --- | --- | --- |
| `hearth.ogg` | the izba, the tavern, the loft — the warm rooms | Medieval: The Old Tower Inn | RandomMind | **CC0 1.0** | <https://opengameart.org/content/medieval-the-old-tower-inn> |
| `road.ogg` | the road to the forest, the ride south | Medieval: Exploration | RandomMind | **CC0 1.0** | <https://opengameart.org/content/medieval-exploration> |
| `still.ogg` | the inn after everything — steady, fed, no dark note in it | Medieval: The Bard's Tale | RandomMind | **CC0 1.0** | <https://opengameart.org/content/medieval-the-bards-tale> |
| `camp.ogg` | the camp, the boar, the last good evening | War Theme | Spring Spring | **CC0 1.0** | <https://opengameart.org/content/war-theme> |
| `rain.ogg` | the night of the camp and the killing | rain and thunders (Dark Rainy Night ambience) | kindland | **CC0 1.0** | <https://opengameart.org/content/rain-and-thunders> |
| `bowl.ogg` | a clay pot set down: the food, every time | 50 RPG sound effects | Kenney | **CC0 1.0** | <https://opengameart.org/content/50-rpg-sound-effects> |
| `door.ogg` | the door closing on him, the neighbour at the door, the inn door | Door Open, Door Close Set | qubodup | **CC0 1.0** | <https://opengameart.org/content/door-open-door-close-set> |
| `step.ogg` | walking out of the house, into the tavern, across the camp | Fantozzi's Footsteps (Grass/Sand & Stone) | qubodup | **CC0 1.0** | <https://opengameart.org/content/fantozzis-footsteps-grasssand-stone> |
| `knife.ogg` | the hand coming down, twice | 50 RPG sound effects | Kenney | **CC0 1.0** | <https://opengameart.org/content/50-rpg-sound-effects> |
| `splat.ogg` | the cut across the mother's throat, chapter two | Wet Squish Slurp Impacts (impactsplat03) | Independent.nu | **CC0 1.0** | <https://opengameart.org/content/8-wet-squish-slurp-impacts> |
| `horse.ogg` | the ride out of the camp — the last thing in chapter five | Horse Gallop on different surfaces (grass) | StephenSaldanha, via congusbongus | **CC0 1.0** | <https://opengameart.org/content/horse-gallop-on-different-surfaces> |
| `boar.ogg` | the boar turning around | Animal or beast sounds (growl) | qubodup | **CC0 1.0** | <https://opengameart.org/content/animal-or-beast-sounds> |

Seam ratios after preparation (a value near 1.0 means the loop point is as smooth as the music
itself): `hearth` 1.34, `road` 1.51, `still` 0.49, `camp` 1.43, `rain` 3.46. The rain bed needed a
twelve-second crossfade instead of four — it is noise, and a noise bed folds badly at a short seam.

The horse went through three attempts: a universal-library trot ("Horse Trotting"), a
public-domain whinny from Wikimedia Commons, and a six-horse recording, all rejected by ear. What
shipped is the *grass* stride from congusbongus's foley pack, derived from StephenSaldanha's
`SRS_Foley_Horse_Galloping` (CC0), repeated to three seconds so it reads as a departure rather than
a single step.

(An earlier attempt — a folio trot ("Horse Trotting") and a public-domain
whinny from Wikimedia Commons — both came back from the owner as unusable, and he is right: the
library trot is hands clapped against a table, and the whinny is a recording of a distressed animal
fed through a bad microphone. The scene does not need it: Yan saddles a horse for the first time in
his life, the horse stands and puts up with him, and silence under rain carries that better than a
sound effect. Nothing was kept from either attempt; `art/raw/yan/dropped/horse_rejected.ogg` is the
folio trot, kept only as the record of what was tried.
