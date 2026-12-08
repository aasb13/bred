# AGENTS.md

Operating manual for any agent or LLM working in this repository. Read this before generating
artwork, writing Ren'Py script, or touching the build. It records what exists, what was verified,
and the conventions that keep the novels coherent.

---

## 0. How to work here

Five rules about the agent, not about the code.

1. **An exit code is not evidence.** A script returning 0 says nothing about the files. Before saying a
   change landed, look at the files themselves — names, dates, sizes, what is in the folder.
2. **Read a destructive flag before using it.** `--prune`, `--force`, `--delete`, `rm`, `os.remove`:
   read the code that honours the flag and the condition it acts on, then run it. Never the other way
   round.
3. **Do exactly what was named.** Three character sets means three sets, not all eleven. Sprites mean
   sprite files, not a release build. Extra work is not initiative, it is damage.
4. **Never fake eyes.** No PIL, no contact sheets, no brightness correlation, no difference maps to
   decide what a picture shows. See §5.10 rule 7 and §5.11: a person looks, or the description CLI is
   run, and nothing else.
5. **Do not fill gaps by guessing.** When a request can be read two ways, ask one short question. Do
   not pick the reading that produces more work, and do not assume the biggest reading is the wanted
   one.
6. **Nothing is synthesised in code.** Music and every sound effect are downloaded from the internet
   in CC0 or CC BY, credited in `art/audio-credits.md`. No numpy noise, no procedural beds, no
   generated ogg or wav, no generator script — a hand-written sound is not a fallback, it is the
   wrong answer. Images are the one thing rendered rather than downloaded, and only through ComfyUI
   (§5).

## 1. What this project is

A **series of short visual novels** built with Ren'Py.

- **Script, backgrounds, sprites, CGs and sound effects are made by AI.** Music beds are the one
  exception: there is no audio model on this machine, and a procedural noise bed under a slow VN
  reads as static, so the beds are sourced CC0 / CC BY tracks, credited in `art/audio-credits.md`.
  No commissioned art, no stock image pack, no runtime downloads.
- **No artwork or audio in git.** `game/images/` and `game/audio/` are gitignored: the files stay on
  the build machine and reach the player loose from the CDN (§2.1), so a clone holds only script,
  tooling and documentation.
- **Every novel runs fully offline once the content is on disk.** No telemetry, no remote fonts;
  the only request a build makes is for content it does not hold yet, and a copy whose cache is
  filled needs no network at all.
- Art comes from a local ComfyUI instance (§5). Script is written directly in `.rpy`.

## 2. Ground rules

1. **Network only through the content loader.** Game code reaches the network in exactly one
   place: `game/common/cdn.rpy`. It reads `content/<n>/content.json`, then pulls the pictures and
   sounds it lists **one file at a time** into `~/.renpy/<save_directory>/content/v<n>/`, skipping
   what is already there; a file the library asks for before the sweep has reached it is fetched on
   demand through the same loader callback. A content release therefore moves only what changed:
   `scripts/push_content.py` rsyncs the loose tree (`content/<n>/images/`, `content/<n>/audio/`)
   and the index beside it. Nothing else may call `urlopen` or `renpy.fetch`, no picture or sound is
   bundled into the desktop and Android builds, and the web build ships them loose so the browser
   streams them from the same host. Fonts stay bundled.
2. **Images are generated, not fetched.** Never download an image into the repo. If an asset is
   missing, generate it through ComfyUI (§5) or leave a documented placeholder. Audio is the one
   exception, and only for music: CC0 or CC BY only, because CC BY needs a credit the game can give,
   and every source recorded in `art/audio-credits.md` with its licence and URL.
3. **Deleted or overwritten art is regenerable, a good prompt is not.** When you produce an asset
   you keep, record its prompt, seed, model and LoRA stack in `art/manifest.md` (§6.4).
4. **`game/gui/` is engine-generated.** It is created by the Ren'Py launcher's image generator.
   Don't hand-edit those PNGs; change `game/gui.rpy` variables and regenerate (§4.3).
5. **Don't commit build output.** `.rpyc`, `game/cache/`, `game/saves/`, `log.txt`, `traceback.txt`
   are ignored and stay out of git.
6. **One generation is one frame. No PIL gate, no automatic retry, no deletion.**
   A rendered file is final the moment it lands on disk. Never re-render because a number from
   `qa.py` (coverage, luminance, corner alpha, green fringe) fell outside a threshold, and never
   delete or overwrite a frame that already exists. Thresholds are proxies written by someone who
   could not see the image; the only real judge is a person looking at the picture. If a frame
   looks wrong, a person says which one and it is re-rendered **once**. See §5.10.
   Autonomy here means: render what is missing, then stop.
7. **Commit after every change.** The worktree is not a drafts folder: the moment a change is done
   and checked, it goes into git, before the next change starts. One change, one commit, with a
   message that says what changed and why — not "upd". Art, script, translation batches, tooling and
   documentation alike. This keeps `git status` empty as the working state, so the next diff is only
   what was actually done, and any regressions can be bisected. Exceptions are exactly the ones
   above: build output stays ignored (§2.5), and nothing that has not been checked is committed just
   to keep the habit. If a change spans several independent parts, commit it as several commits —
   one per part — in the same pass.

8. **This machine is not yours.** It is a person's laptop, and its RAM, its GPU and its
   processes belong to them. Install what you were asked to install, then stop. Do not start
   what nobody asked you to start — no ComfyUI server, no model load, no test render, no long
   build, no download queue — unless the request says so in words. "Set up the environment"
   means the environment, not a smoke test that runs it.

   Before any job that loads weights or spawns a server, read `free -h` and
   `nvidia-smi --query-gpu=memory.total,memory.used`. ComfyUI with a 4 GB card keeps most of a
   model in system RAM, so a "small" render can ask for gigabytes there; with no swap on this
   machine the kernel's answer is a hard OOM kill of whatever it picks, and that has already
   taken the desktop down once. If free memory is not comfortably above what the job needs,
   say so and wait for a decision instead of trying it.

   Same for installs: `uv pip install` into a venv is fine when asked for. Replacing a system
   package, a driver, or the person's global git config is not, and neither is leaving a
   background process alive behind you — kill it and check with `pgrep` before you report.

## 3. Repository map

```
bred/
├── game/
│   ├── shell/              # the machine: main menu, boot, interjections, protocol, credits
│   ├── common/             # characters, transforms, audio helpers, persistent state
│   ├── stories/fireworks/  # novel #1: ch1.rpy … ch6.rpy
│   ├── stories/tokens/     # novel #2: prologue, ch1, five routes, ch5, ch6
│   ├── stories/ration/     # novel #3: prologue, ch1 … ch5
│   ├── stories/yan/        # novel #4: prologue, ch1 … ch7 (part two not written)
│   ├── tl/ru/              # Russian interface strings (config.language = "ru")
│   ├── tl/english/         # the English translation: one stub file per story file
│   ├── fonts/              # Noto Sans + Noto Serif, Cyrillic-verified, bundled
│   ├── options.rpy         # config.name, language, build settings
│   ├── gui.rpy             # GUI variables — resolution, colours, fonts
│   ├── screens.rpy         # stock screens; the only edit is `use fw_pref_language`
│   │                       # + `use fw_pref_machine` in preferences
│   ├── images/{fw,tokens,ration,yan}/  # per-novel artwork — see §6
│   ├── audio/{fw,tk,rt,yan}/  # per-novel audio; beds and effects all downloaded
│   ├── gui/                # launcher-generated button/bar/frame art — do not edit
│   └── libs/               # third-party .rpy libraries, if ever needed
├── docs/
│   ├── yan-world.md        # «Нож»: место, время, деньги, география, власть
│   ├── yan-people.md       # «Нож»: кто есть, как выглядит и говорит, чего хочет
│   ├── yan-bible.md        # «Нож»: деньги, сроки, мотивы — таблицей
│   └── screens/            # screenshots of the package
├── art/
│   ├── style.md            # the series look: artist tags, style blocks, seeds
│   ├── spec-fireworks.md   # every asset novel #1 needs, with final filenames
│   ├── manifest.md         # what was actually generated, with prompts and seeds
│   ├── audio-credits.md    # sourced music: title, author, licence, URL
│   └── probes/             # pipeline probes, not shipped
├── scripts/                # every tool: comfy.py, qa.py, manifest.py, music_prep.py,
│                           # gen_*.py, text_extract.py, publish.py, push_content.py
├── deploy/ascdn/           # the host application and its unit
├── deploy.py               # content, web, archives, updates.json, server, one command
├── run.sh                  # launches the game against the SDK
├── README.md
└── AGENTS.md
```

### 3.1 Multiple novels in one program

The series ships as **one Ren'Py build with one frame**, not one build per novel and not one menu
screen per novel. A "novel" is a label plus a folder of assets.

**The frame is the machine (the game is BRED).** The main menu is a single screen showing a machine the size of a planet:
endless racks, cold blue light. It is the narrator and the container — every novel is a simulation
running inside it. It is not a character in any story and never appears in a scene.

What that buys, and the rules that keep it from becoming a gimmick:

- **It speaks at first launch, once.** `label machine_boot` runs on the first `Start()` only,
  asks the player's name, and never repeats. `persistent.machine_seen_intro` gates it.
- **The conversation survives everything.** The name and the protocol live in `persistent`, never
  in a save: `persistent.machine_name`, `persistent.machine_log` (capped at 40 lines). Loading an
  old save does not roll the protocol back, and wiping saves does not erase it.
- **It is never a menu option.** There is no "talk" button and no dialogue screen: the player
  cannot start a conversation, because the machine talks when it wants to. Monologues live in
  `MACHINE_MONOLOGUES` keyed by trigger, and `call machine_interject("key")` drops one into the
  scene without stopping anything. Triggers in the first novel: `again` (you left mid-night and
  came back), `math` (unprompted, between chapters three and four), `before_dawn`, and
  `after_boat` / `after_shore` on exit. Adding a monologue means adding a key, never a screen.
- **It can stop time.** `call machine_stop("…")` overlays `screen machine_pause` on the live scene
  — the scene is never reloaded — says one line, and lifts the overlay. Use it sparingly: once
  after chapter one, never as a running commentary.
- **It can eject the player.** `call machine_eject("…")` says one line and calls
  `renpy.full_restart()`, which drops to the container. This is the normal ending of every novel,
  so the player always returns to the machine rather than to a "continue" button.
- **It never explains its mathematics, and never cites a source.** Asked whether it is clever, the
  machine answers with a barrage of real terms — `DiscreteSeries`, `FockDualPair`, `CriticalPair`,
  `HasSmallRatios`, `BlockDescentVanishes`, `BesselIndex`, `HyperbolicBasis`, `Haar` — dropped
  without a single line of context, so the player reads twelve sentences and understands none.
  The vocabulary is genuine (harvested from `leanprover-community/riemann-hypothesis`), the
  explanation is deliberately absent. Do not add "in other words", do not name the proof, do not
  quote counts or repositories in dialogue: the effect only works if the player is left outside.
  It does **not** do humility: asked whether it understands the proof, it says yes, whole, and
  then proves it by reading the player's own state back to them — name, session count, how many
  dawns they never reached — all from `persistent`. The machine is omniscient within its own
  container, and the one thing it cannot predict is the player's choice.
- **It is a jailer, and it never says so outright.** The container is not a frame the player can
  leave: the nights exist so there is always something to do, and a player who is busy does not
  look for the door. This is told in hints only. Nothing the machine says about the outside world
  may be verifiable, no mechanism is ever explained, it still appears in no scene, and every hint
  has to be deniable on a first read: the `выход: не предусмотрен` line appears in the hub panel
  only after the first ending, the body report waits for a second visit after an ending, and the
  admission — «Двери нет… Я держу тебя тем, что тебе интересно» — waits for all six endings. One
  thing it never meant to say, the name it signs itself with, slips out once in the first-launch
  introduction (`label machine_slip`, «царь плоти —»), is cut off mid-word and cancelled with
  «Этого не было.»; the flag `persistent.machine_slipped` makes sure it happens once ever, and the
  line is never explained or repeated. If a line explains instead of unsettling, it does not belong.
- **Its voice is `define machine = Character(...)` with no image and no attributes.** Never write
  `machine happy "…"` — it has no sprite and Ren'Py will raise on say attributes.
- **One entry in the list, however many novels there are.** Adding a novel adds a row to
  `screen main_menu`, a `label story_<slug>` in `game/shell/hub.rpy`, and its own folders. It does
  not add a screen.

Layout:

```
game/
├── shell/                  # hub: story select, gallery, settings, credits
│   ├── hub.rpy             # label start -> hub loop -> dispatch into a story
│   └── hub_screens.rpy     # story cards, progress, back-to-hub
├── common/                 # characters, transforms, transitions, styles, shared audio
├── stories/<slug>/         # one folder per novel: script.rpy (+ per-novel screens)
├── images/<slug>/          # per-novel art; filenames stay globally unique (§6.1)
└── audio/<slug>/
```

Mechanics that make it work:

- **`label start` lives in the hub**, not in a novel. It shows the story picker; picking one calls
  `label story_<slug>`, and each novel ends with `return`, which drops back to the hub.
- **Asset names are global.** Ren'Py's automatic image definitions ignore subdirectories
  (`game/images/hs/bg classroom.png` still defines `bg classroom`), so two novels cannot both own
  `bg classroom`. Prefix by novel: `bg hs classroom`, `bg cafe counter`. The folder is for humans
  and for build tooling, not for scoping.
- **Saves are global too, but labelable.** Set `save_name = "<Novel> — ch. N"` in each novel; the
  stock file slots already display it via `FileSaveName`, and the load screen can filter with
  `renpy.slot_json(slot)["_save_name"]`. Loading a save always resumes that novel's label, so
  cross-novel saves are harmless.
- **Progress is per novel**: `persistent.seen_<slug>`, `persistent.ending_<slug>`, set when a
  novel's label finishes and read by the hub to show what is unlocked.
- **Dialogue is data.** Every say statement is `$ say_line(who, "<slug>/<chapter>:<key>", "текст")`:
  the sentence is looked up in `game/text/<slug>/<chapter>.json` through the content loader and the
  copy in the script is only the fallback. Change the JSON on the host and the next line a player
  reaches is the new one — no build, no restart. `scripts/text_extract.py --story <slug>` rewrites
  the script and regenerates the JSON; a translated line carries both languages there
  (`{"ru": …, "en": …}`) and `say_line` picks by `_preferences.language`.
- **Shared look lives in `common/`**: one set of character definitions, transforms and the style
  block, so all novels are visibly one series.
- **One build means one release.** A bug in one novel forces a patch of the whole anthology. If a
  novel ever needs its own store page, rating or release cadence, split it into its own project and
  reuse `game/common/` — that is the only reason to break the single-build rule.

## 4. Ren'Py

### 4.1 Engine and SDK

| Fact | Value |
| --- | --- |
| Ren'Py | **8.6.2** (`8.6.2.26112614`) |
| SDK location | `~/renpy-sdk` (kept outside the repo on purpose) |
| Project resolution | **1920×1080**, GUI generated at that size |
| Theme | dark, accent `#0099cc`, boring `#000000` |
| `config.name` / `build.name` | `BRED` / `bred` |
| Python bundled with SDK | 3.12 (system Python 3.14 is not used) |

### 4.2 Commands

```bash
./run.sh                                    # play the game
./run.sh lint                               # script check; must be clean before you claim done
./run.sh compile                            # force recompile
~/renpy-sdk/renpy.sh ~/renpy-sdk/launcher distribute . --destination /tmp/dists
                                            # build offline distributables — the
                                            # `distribute` command is registered by the
                                            # launcher, not by the engine, so renpy.sh .
                                            # distribute is an unknown command in 8.6.2
./run.sh gui_images                         # regenerate game/gui/ from gui.rpy variables
RENPY_SDK=/path/to/sdk ./run.sh             # override the SDK location
```

`lint` reports two harmless warnings on the stock placeholder script (`'bg room' is not an image`,
`'eileen happy' is not an image`). They disappear once real artwork exists.

### 4.3 Regenerating the GUI

The GUI art is procedural. To change the accent colour, resolution or button shapes: edit the
`gui.*` variables in `game/gui.rpy`, then run `./run.sh gui_images` for the desktop set and
`SDL_VIDEODRIVER=dummy RENPY_VARIANT="small phone" ./run.sh gui_images` for the phone set.
Both runs write into `game/gui/` and keep `.bak` copies; delete the `.bak` files afterwards.

## 5. Art generation — ComfyUI

### 5.1 Endpoint and host

| Fact | Value |
| --- | --- |
| API base | `http://127.0.0.1:8188` |
| ComfyUI version | **0.46.0** (frontend 1.59.15, templates 0.11.118) |
| Launch command on the host | `main.py --listen 0.0.0.0 --port 8188` |
| GPU | **NVIDIA RTX 4060 Ti, 8 GB VRAM** (cuda:0) |
| Host RAM | 64 GB |
| PyTorch / Python | 2.14.1+cu130 / 3.12.16 |
| Auth | none |

The instance is **not on this device**. Port 8188 is an SSH tunnel (`ss -ltnp` shows `ssh` holding
`127.0.0.1:8188`), so the model files and `output/` directory live on the remote box. You can talk
to the API and pull files over HTTP, but you cannot read the ComfyUI install directory from here.
If `/system_stats` refuses the connection, the **tunnel** is down rather than ComfyUI having
crashed — re-establish the forward on the host before debugging anything else.

### 5.2 API cheat sheet

| Call | Purpose |
| --- | --- |
| `GET /system_stats` | version, GPU, VRAM, RAM |
| `GET /models` | list of model folders |
| `GET /models/<folder>` | filenames in that folder — **the authoritative inventory** |
| `GET /object_info` | every node class + its exact input names and combo options (~2.4 MB) |
| `POST /prompt` `{"prompt": <api-graph>, "client_id": "<uuid>"}` | queue a job → `{"prompt_id": …}` |
| `GET /queue` | running + pending jobs |
| `GET /history/<prompt_id>` | outputs of a finished job (absent while queued) |
| `GET /view?filename=<f>&subfolder=<s>&type=output` | download a produced image |
| `GET /userdata?dir=workflows&recurse=true` | saved UI workflows |

Graphs are submitted in **API format**: a flat dict of `"<id>": {"class_type": …, "inputs": …}`
with links written as `["<upstream id>", <output slot>]`. The UI-format workflow saved in ComfyUI
cannot be posted directly; the subgraph must be flattened.

Verified reference script (8 s round trip, produce and fetch one image):

```python
import json, time, urllib.request, uuid
B = "http://127.0.0.1:8188"
graph = {
 "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "anima-aesthetic-v1.0.safetensors", "weight_dtype": "default"}},
 "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_06b_base.safetensors", "type": "stable_diffusion", "device": "default"}},
 "3": {"class_type": "VAELoader", "inputs": {"vae_name": "qwen_image_vae.safetensors"}},
 "4": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["1", 0], "lora_name": "anima-turbo-lora-v0.2.safetensors", "strength_model": 1.0}},
 "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": "<positive prompt>"}},
 "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": "<negative prompt>"}},
 "7": {"class_type": "EmptyLatentImage", "inputs": {"width": 1024, "height": 1536, "batch_size": 1}},
 "8": {"class_type": "KSampler", "inputs": {"model": ["4", 0], "seed": 777, "steps": 8, "cfg": 1.0,
        "sampler_name": "euler", "scheduler": "simple", "positive": ["5", 0], "negative": ["6", 0],
        "latent_image": ["7", 0], "denoise": 1.0}},
 "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["3", 0]}},
 "10": {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": "vn/aoi"}},
}
req = urllib.request.Request(B + "/prompt", data=json.dumps({"prompt": graph, "client_id": str(uuid.uuid4())}).encode(),
                             headers={"Content-Type": "application/json"})
pid = json.load(urllib.request.urlopen(req))["prompt_id"]
while True:                                  # poll /history until the job appears
    time.sleep(3)
    hist = json.load(urllib.request.urlopen(f"{B}/history/{pid}"))
    if pid in hist:
        print(hist[pid]["outputs"]); break
```

`SaveImage.filename_prefix` uses `/` for subfolders, so `vn/aoi` writes to
`<remote>/output/vn/aoi_00001_.png`. Drop `LoraLoaderModelOnly` (and repoint node 8's `model` to
`["1", 0]`) when you want the non-turbo recipe.

### 5.3 Installed models (verified via `GET /models/<folder>`)

| Folder | File | Role |
| --- | --- | --- |
| `diffusion_models` | `anima-aesthetic-v1.0.safetensors` | **Anima-Aesthetic v1.0** — 2B anime/illustration model, 512²–1536² native |
| `diffusion_models` | `qwen-image-2.1-turbo-Q4_K_M.gguf` | **Qwen-Image 2.1 Turbo at Q4_K_M** (4.20 GB) — the Qwen side, loaded with `UnetLoaderGGUF` (§5.5) |
| `text_encoders` | `qwen_3_06b_base.safetensors` | Anima's encoder. Load with `CLIPLoader type="stable_diffusion"` |
| `text_encoders` | `qwen3vl_8b_int8_convrot.safetensors` | Qwen3-VL 8B — **QI2's diffusion text encoder** (`CLIPLoader type="qwen_image"`). Also serves the Qwen-Image 1.x / Edit-2509 nodes |
| `text_encoders` | `Qwen-Image-2.1-PE-T2I.Q4_K_M.gguf` | the optional **prompt rewriter**, not a diffusion encoder — an LLM that expands a short request into a long prompt before generation. ComfyUI-GGUF cannot load it (arch `qwen35` unsupported), so it is only useful through llama.cpp or Unsloth Desktop |
| `vae` | `qwen_image_vae.safetensors` | Qwen-Image VAE — use with Anima **and** Qwen-Image |
| `vae` | `qwen_image_2.1_vae_bf16.safetensors` | Qwen-Image 2.1 VAE |
| `loras` | `anima-turbo-lora-v0.2.safetensors` | Anima-Turbo distillation LoRA — 8–12 steps at CFG 1 |
| `checkpoints` | *(empty)* | no Illustrious/SDXL checkpoints |
| `upscale_models`, `controlnet`, `clip_vision`, `detection`, `sam3`, `background_removal`, `style_models`, `model_patches`, `embeddings` | *(empty)* | |

Saved UI workflow: `Anima_Aesthetic_v1.0_t2i.json` — a 1024×1024 txt2img graph with a turbo
switch (30 steps / CFG 4 ↔ 8 steps / CFG 1) and the negative prompt
`worst quality, low quality, score_1, score_2, score_3, blurry, jpeg artifacts, sepia`.

### 5.4 What is not installed yet (check before promising a pipeline)

Both model families work (§5.5). What is still missing:

| Missing | Blocks | Fix |
| --- | --- | --- |
| background LoRA / character LoRA | the "one model per asset class" plan — characters and backgrounds currently share bare Anima-Aesthetic + its turbo LoRA, or bare QI2 | drop LoRAs into `models/loras/qwen/VNCCS/` (VNCCS's layout) or `models/loras/` |
| `diffusion_models/seedvr2_3b_*`, `vae/ema_vae_fp16` | VNCCS's upscale stage (its `widget_data` already names `seedvr2_3b_fp8_e4m3fn.safetensors` + `ema_vae_fp16.safetensors`) | §5.9, second block |
| `sam3/sam3.1_multiplex_*` | `use_sam3_recovery_mask` in `VNCCSChromaKey` / the generator's `bg_remove` stage | §5.9, third block |
| `checkpoints/Illustrious/*` | the VNCCS `Illustrious`/SDXL family | only if a novel wants that look |

**QI2 runs at Q4_K_M here.** The 8 GB card is the constraint, so the Qwen side is standardised on
4-bit GGUF (4.2 GB UNET + the existing 9.35 GB int8 Qwen3-VL encoder) rather than bf16 weights.
Anything that expects `qwen_image_2.1_*.safetensors` will not find it — use `UnetLoaderGGUF`.

Traps that cost real time:

- **The QI2 VAE must be the complete file.** A download cut ~1 KB short still parses, then ComfyUI
  falls back to its Hunyuan-VAE guess and reports a wall of `size mismatch for
  encoder.conv_in.weight` shapes that reads like a code bug. Check the byte count against Hugging
  Face first: `vae/qwen_image_2.1_vae_bf16.safetensors` is exactly **675,509,688 bytes**.
- **GGUF loading is not core ComfyUI.** It needs the `ComfyUI-GGUF` pack *and* its `gguf` Python
  module inside ComfyUI's venv; otherwise the pack logs `IMPORT FAILED` at startup and every
  `.gguf` silently disappears from `UnetLoaderGGUF` and `/models/diffusion_models`.
- **QI2 snaps to a /32 grid.** Ask for 1920×1080 and you get 1920×1088. Pick sizes on the grid, or
  use the `ResolutionSelector` from the stock template.
- **`Qwen-Image-2.1-PE-T2I` is a prompt rewriter, not an encoder.** It expands a short request into
  a long prompt ahead of generation. Nothing breaks by ignoring it, and ComfyUI-GGUF refuses its
  GGUF because the arch tag `qwen35` is not in the pack's text-arch list.

Verify with `curl -s localhost:8188/models/loras` before you rely on a file. Never assume a model
from this document is still present — the inventory is one HTTP call away.

### 5.5 Verified generation recipes

Both measured on the 4060 Ti through this API, 1024²-1536² canvases, batch 1:

| Recipe | Graph | Time | Use for |
| --- | --- | --- | --- |
| **Turbo** | Anima + `anima-turbo-lora-v0.2` @1.0, `euler`/`simple`, **8 steps, CFG 1.0**, any canvas | **1024²: 8.0 s**, **1024×1536: 7.3 s** | iterating on prompts, bulk sprite/expression sets |
| **Full** | Anima, no LoRA, `euler`/`simple`, **30 steps, CFG 4.0** | **1920×1080: 46.1 s** | final backgrounds and CGs |
| **Key** | `LoadImage` → `VNCCSChromaKey` → `SaveImage` (defaults, `screen_matte`, `auto`) | **1024×1536: 2.5 s** | turning a sprite generated on a coloured plate into a transparent PNG |
| **QI2 turbo (Q4)** | `UnetLoaderGGUF` → `QwenImage21Cache` → `CLIPLoader` (`qwen3vl_8b_int8_convrot`, type `qwen_image`) → `TextEncodeQwenImage21` → `EmptyLatentImage` → `SamplerCustomAdvanced` (`euler`, `ManualSigmas`, `CFGGuider` at 1.0) | **1024²: 14.4 s warm, 17.9 s cold**; **1920×1088: 24.9 s** | backgrounds and CGs where prompt adherence beats style; output carries an alpha channel |

The QI2 graph is not a plain `KSampler` one. Turbo ships a sigma schedule, so the sampler chain is
`RandomNoise` → `KSamplerSelect` (`euler`) + `CFGGuider` (`cfg 1.0`) + `ManualSigmas` into
`SamplerCustomAdvanced`, with the prompt text encoded by `TextEncodeQwenImage21` (a single node that
emits positive, negative *and* a latent) and the canvas set by `EmptyLatentImage`. The eight-step
schedule, straight from the stock template:

```
1.0, 0.978453, 0.95418, 0.926626, 0.89508, 0.845148, 0.704534, 0.414568, 0
```

A plain `KSampler` at `simple`/8 steps also produces an image, but the template's schedule is what
the distillation was tuned against — keep it for anything you intend to ship.

Model card guidance: 512²–1536² native resolution, 30–50 steps at CFG 4–5 for the full model,
`er_sde` as a neutral default sampler (`euler` is fine and slightly more creative), `euler_a` for
softer thinner lines. 1920×1080 works and is what the project needs, but it is above the model's
stated native range — inspect edges on wide backgrounds, and prefer generating 1536×864 and
upscaling only if you see artefacts.

### 5.6 Prompting Anima

- Trained on Danbooru-style tags, natural-language captions, and mixes of both. Lowercase tags with
  spaces, not underscores (score tags are the exception: `score_1`).
- Positive prefix: `masterpiece, best quality, safe, `. Aesthetic v1.0 is fine-tuned on high-quality
  art with quality tags stripped from captions, so **do not** add `score_*` tags to the positive or
  negative prompt — they push the model into slop.
- Recommended negative: `worst quality, low quality, artist name, blurry, jpeg artifacts, chromatic aberration`.
- Artist tags need the `@` prefix (`@nnn yryr`) or they barely register.
- Series/character names are understood (knowledge cutoff Sept 2025) — name the character, then
  describe hair/eyes/clothing, or the model confuses multi-character prompts.
- Natural language should run at least two sentences; extremely short prompts go off-model.
- It is **not** a realism model. Photoreal prompts produce mush; aim for anime/illustration.
- Prompt weighting is weak by SDXL standards: `(chibi:2)` rather than `(chibi:1.2)`.
- **At the turbo recipe the negative prompt does nothing.** CFG 1.0 never evaluates the
  unconditional branch, so nothing you list in the negative is suppressed — only the positive text
  decides what is in the frame. Adding `chibi, small figure, smoke` to a negative and re-rendering
  is a wasted generation. To remove something, take the words that invite it out of the positive
  prompt and describe the wanted state instead ("plain flat green background above the head",
  not "empty space above the head"); if it still comes back, render that asset with the full
  recipe, where CFG 4 gives the negative its teeth (46 s a frame instead of 7). Pel's four frames
  in «Рацион» are the one set shipped that way.
- Observed: asked for "green background", Anima paints a plausible muted sage/olive, not a chroma
  key green. Budget for keying tolerance (§5.7) instead of expecting `#00ff00`.
- Licence note: the Anima *model* is non-commercial; **its outputs may be used commercially**.

### 5.7 VNCCS — the visual-novel asset pipeline

Installed custom node pack: **VNCCS v3** (`ComfyUI_VNCCS`, HF pack `MIUProject/VNCCS_v3.0`), the
author's purpose-built suite for exactly this job: consistent character sprites, outfits, emotions,
backgrounds, CGs. Use it instead of hand-wiring graphs where it fits. Its own docs live at
`github.com/AHEKOT/ComfyUI_VNCCS/wiki`.

Pipeline order and the node each step runs:

| Step | Node | What it does |
| --- | --- | --- |
| 0 | `VNCCS_ControlCenter` | City-hall node: picks the model family and holds the shared `VNCCS_PIPE` (model, clip, vae, seed, steps, cfg, denoise, sampler, scheduler, LoRA). Everything downstream reads the pipe |
| 1 | `CharacterCreatorV2` | Structured character design (species/skin/body/face/hair/eyes/details + visual style preset). Emits a base character and its sheet path |
| 1.1 | `CharacterCloner` | Same, but from an existing image (download, screenshot, hand-drawn) |
| 2 | `VNCCS_PoseManager` | Pose Studio mannequin or "capture pose from image" → pose images + camera/lighting prompt |
| 3 | `VNCCS_CharacterGenerator` | Poses × character → sprite sheet, face crops, pose generations, upscaled set. `background` = `Green`/`Blue`/`White`/`Alpha` key colour |
| 4 | `VNCCS_ClothesGenerator` / `ClothesDesigner` | Outfit sets on top of the existing sprites |
| 5 | `VNCCS_EmotionsGenerator` / `EmotionGeneratorV2` | Face-region inpaint per emotion (default `face_denoise 0.55`, euler/simple), keeping neck, hair and clothes intact |
| 6 | `VNCCS_BackgroundCreator` → `VNCCS_BackgroundGenerator` | Author/choose a background, then upscale it and render every variant prompt in the list |
| 7 | `VNCCS_CGCreator` | Saved background + posed mannequin(s) → composed CG camera views (needs the 3D-adjacent WorldMirror/TripoSplat path) |
| util | `VNCCSChromaKey`, `VNCCS_MaskExtractor`, `VNCCS_QWEN_Encoder`, `VNCCS_Flux_Klein_Encoder`, `VNCCSSamplerSchedulerPicker`, `VNCCS_AdditionalPoses` | Keying to RGBA, mask pull, reference-image conditioning, sampler picker, extra poses |

Operational notes:

- **Backgrounds and CGs**: `ComfyUI/output/VNCCS/Backgrounds/`. **Sprites**:
  `ComfyUI/output/VNCCS/Characters/`, one folder per character with its sheet. Pull them with
  `GET /view`, they are not on this device.
- Pick the **key colour the character uses least** (green eyes and green hair → use blue). The
  suite keys from the image borders: `tolerance 0.15`, `softness 0.12`, `despill 0.65`,
  `output_mode straight_rgba`, `matte_method screen_matte`. Turn on `use_sam3_recovery_mask` only
  after the SAM/`sam3` models are installed.
- **Sprites are shipped without a background.** Either set `background = Alpha` on
  `VNCCS_CharacterGenerator` (removal happens inside the generator), or run any keyed-colour image
  through this verified graph (§5.5, 2.5 s at 1024×1536, corners come back fully transparent):

  ```python
  {"1": {"class_type": "LoadImage", "inputs": {"image": "<name in ComfyUI input/>"}},
   "2": {"class_type": "VNCCSChromaKey", "inputs": {
       "image": ["1", 0], "tolerance": 0.15, "softness": 0.12, "despill_strength": 0.65,
       "edge_width": 3, "matte_cleanup": 0.1, "foreground_recover": 0.35,
       "edge_decontaminate": 0.75, "edge_choke": 0.08, "matte_method": "screen_matte",
       "screen_mode": "auto", "output_mode": "straight_rgba",
       "use_sam3_recovery_mask": False}},
   "3": {"class_type": "SaveImage", "inputs": {"images": ["2", 0], "filename_prefix": "vn/aoi"}}}
  ```

  Upload the source with `POST /upload/image` (`-F image=@file.png -F overwrite=true -F
  type=input`). The node detects the plate colour from the borders, so a muted sage-green render
  keys as cleanly as a synthetic chroma plate. Output modes: `straight_rgba` for Ren'Py,
  `premultiplied_rgba` only if a downstream tool asks for it.
- Generator settings ride in a `widget_data` JSON string (upscaler mode, bg-remove preset, pose
  sampler, emotion inpaint). Read it from the node's default before overriding — it holds tuned
  values, including `seedvr2` upscaling which **is not installed** (`upscaler.mode` must be set to
  `off`/`lanczos` style until it is).
- The `model` combo on `VNCCSStylePreviewTest` offers `Anima` and `QI2`; both resolve now (§5.5).
  VNCCS's own QI2 path expects the int8 UNET names, so if it cannot find its model, point the
  Control Center at the Anima family and use the QI2 graph directly instead.

### 5.8 Consistency protocol — "keep it all linked"

The novels must look like one show, not a clip reel. Rules, in priority order:

1. **One style block, shared verbatim by every prompt** — both characters and backgrounds. Keep it
   in one place and paste it unchanged:

   ```
   masterpiece, best quality, safe, anime illustration, clean lineart, soft cel shading,
   muted warm palette, 2010s tv anime background art, @<artist>
   ```

   Only the artist tag and subject tags change per asset. Changing the style block per image is the
   single fastest way to break the look.

2. **Two artist tags, fixed by role.** Anima's style is heavily driven by `@artist`. Characters and
   scenery are different asset classes and want different hands, exactly as in real anime
   production: **`@kantoku`** for sprites, **`@shinkai makoto`** for backgrounds and CGs. What
   matters is that each role is fixed for the whole series and never mixed — not that there is
   only one tag. Never introduce a third. Record both in the manifest.
3. **One character sheet per character, reused as the reference image.** Clone, pose, clothes and
   emotion passes all read the same sheet (`VNCCS_QWEN_Encoder` / `VNCCS_CharacterGenerator` take
   it as `character`). Do not re-describe a character from scratch for a new expression.
4. **Fixed seeds per character.** Bump the seed for variants, never for the base sheet; a changed
   base sheet invalidates every sprite derived from it.
5. **One palette.** Backgrounds stay in the series palette (muted warm; desaturated shadows, warm
   highlights) so sprites keyed off a studio-flat background still sit in the scene. Grade a
   background down before compositing rather than letting it out-shout the sprite.
6. **Consistent camera and scale.** Sprites: same canvas (`1024×1536`), same eye-line, same crop
   (cowboy/full body per character, never both), feet at a fixed y. Backgrounds: 1920×1080, and
   the horizon/vanishing point chosen per location and reused.
7. **Match the light direction** between sprite and background. The sprite is lit from the same
   side as the room it is dropped into, or the composite reads as pasted.
8. **Same sampler/scheduler/model family for a set.** Mixing turbo and full renders inside one set
   produces visible style drift; render a whole character set in one mode.

### 5.9 Installing models (exact commands)

Run these **on the ComfyUI host**, not on this device — the models live next to the server behind
the SSH tunnel. `--local-dir "$COMFY/models"` preserves each repo's own `diffusion_models/`,
`text_encoders/`, `vae/` subfolder, which is exactly ComfyUI's layout.

```bash
pip install -U "huggingface_hub[hf_transfer]"
export HF_HUB_ENABLE_HF_TRANSFER=1
COMFY=~/ComfyUI          # adjust to the real install path
```

**1. Qwen-Image 2.1 ("QI2") — the Qwen half of the plan, at Q4.** This is what the box runs today;
the block below reproduces it on a fresh machine. QI2 needs three pieces: a UNET, `qwen3vl_8b` as
its diffusion text encoder, and its own 4-channel VAE.

```bash
# a. GGUF loading needs the ComfyUI-GGUF node pack AND its python module inside ComfyUI's venv.
cd "$COMFY/custom_nodes" && git clone https://github.com/city96/ComfyUI-GGUF
uv pip install --python "$COMFY/.venv/bin/python" gguf     # or .venv/bin/python -m pip install gguf
#    a restart is required; the startup log must not say "IMPORT FAILED" for ComfyUI-GGUF

# b. turbo UNET at Q4_K_M (4.20 GB)
hf download unsloth/Qwen-Image-2.1-Turbo-GGUF qwen-image-2.1-turbo-Q4_K_M.gguf \
  --local-dir "$COMFY/models/diffusion_models"

# c. the diffusion text encoder (9.35 GB int8) and the 4-channel VAE (675,509,688 bytes — check it)
hf download Comfy-Org/Qwen-Image-2.1 \
  text_encoders/qwen3vl_8b_int8_convrot.safetensors \
  vae/qwen_image_2.1_vae_bf16.safetensors \
  --local-dir "$COMFY/models"
```

Graph (verified, §5.5): `UnetLoaderGGUF` → `QwenImage21Cache` → `CLIPLoader` (`qwen3vl_8b_int8_convrot`,
type `qwen_image`) → `TextEncodeQwenImage21` → `EmptyLatentImage` → `SamplerCustomAdvanced` with
`KSamplerSelect` `euler`, `CFGGuider` at 1.0 and the 8-step `ManualSigmas` list → `VAEDecode` →
`SaveImage`.

The optional **prompt rewriter** is a different file, `Qwen-Image-2.1-PE-T2I` (Comfy-Org ships it as
`text_encoders/qwen3.5_9b_qwen_image_2.1_pe_t2i.int8_convrot.safetensors`, loaded with
`CLIPLoader type="stable_diffusion"`). It enlarges a short request into a detailed prompt before
generation. It is not needed for the image path, and its GGUF quant cannot be loaded by
ComfyUI-GGUF at all (`Unexpected text model architecture type in GGUF file: 'qwen35'`).

If VRAM is still tight, two knobs, in order: set `device = cpu` on the CLIP loader so encoding
happens in the host's 64 GB of RAM, and set `QwenImage21Cache` to `int8` or `int4` with
`device = cpu`. Reach for `qwen-image-2.1-turbo-Q3_K_M.gguf` (3.17 GB) only if Q4 still OOMs —
Unsloth's own LPIPS table puts Q3 visibly behind Q4 at 8 steps.

Alternatives, if the card ever grows: `qwen_image_2.1_turbo_int8_convrot.safetensors` (7.26 GB,
the UNET the official template ships with) or the `bf16` pair (14.2 GB each). On this box both mean
offloading every step.

**2. SeedVR2 upscaler** — VNCCS's `widget_data` already asks for these exact names:

```bash
hf download Comfy-Org/SeedVR2 \
  diffusion_models/seedvr2_3b_fp8_e4m3fn.safetensors \
  vae/ema_vae_fp16.safetensors \
  --local-dir "$COMFY/models"
```

**3. SAM 3.1** — enables `use_sam3_recovery_mask` for cleaner hair and edges when keying sprites:

```bash
hf download Comfy-Org/sam3.1 checkpoints/sam3.1_multiplex_fp16.safetensors --local-dir /tmp/sam3dl
mv /tmp/sam3dl/checkpoints/sam3.1_multiplex_fp16.safetensors "$COMFY/models/sam3/"
```

**4. Optional: Anima v1.1** — the repo now ships `anima-aesthetic-v1.1` and `anima-turbo-v1.1`;
this box has v1.0.

```bash
hf download circlestone-labs/Anima \
  split_files/diffusion_models/anima-aesthetic-v1.1.safetensors \
  split_files/diffusion_models/anima-turbo-v1.1.safetensors \
  --local-dir /tmp/animadl
mv /tmp/animadl/split_files/diffusion_models/*.safetensors "$COMFY/models/diffusion_models/"
```

Restart ComfyUI after installing so it rescans the folders, then confirm everything landed:

```bash
curl -s localhost:8188/models/diffusion_models
curl -s localhost:8188/models/text_encoders
curl -s localhost:8188/models/vae
curl -s localhost:8188/models/sam3
```

### 5.10 Rendering policy — one frame, then stop

This rule exists because a generator once re-rendered eight sprites in a row, and then deleted and
re-rendered three backgrounds, all because `qa.py` returned a number it did not like. Nobody in that
loop could see the images, so the numbers were the only signal, and the numbers were wrong about what
mattered: a cowboy-shot figure legitimately covers 65–72 % of the frame, and a hair strand legitimately
touches a corner.

Rules, in force for every generator in `scripts/`:

1. **Generate what is missing.** A file that exists is skipped — by existence alone, never by a qa
   verdict. `--force` is the only way to overwrite, and it is a human's decision.
2. **One attempt per file.** `MAX_ATTEMPTS = 1`, `ATTEMPTS = 1`, `attempts=1`. No seed bumping, no
   retry loop, no `while` over thresholds.
3. **Never delete art.** Not to "clean up", not to redo it. `os.remove` on anything under
   `game/images/` or `art/raw/` is forbidden outside a person's explicit instruction.
4. **`qa.py` is a measuring tool, not a gate.** `python3 scripts/gen_tk_bg.py --report` prints
   numbers when a human asks for them. Nothing branches on those numbers.
5. **A person's eyes close the loop.** An agent may say "this frame is here, look at it" and attach
   it. It may not say "this frame is wrong" on the strength of a pixel statistic alone; a corner that
   is 100 % opaque may be hair, and 70 % coverage may be the intended framing. The one
   cheap way to get a description without a human is the vision CLI in §5.11 — sparingly.
6. **Report, don't fix.** If a generator or a check disagrees with itself, the agent's job is to stop
   and report the file names — not to iterate. Ten silent retries cost more than one honest question.
7. **No PIL as eyes.** An agent never uses PIL — crops, contact sheets, thumbnails, brightness
   correlation, difference maps — to look at, compare or judge a rendered frame. PIL shows an agent
   nothing: it returns numbers, and a number cannot tell whether two frames hold the same house or
   the same face. To learn what is in a picture, use the description CLI in §5.11 or ask the person;
   to show several frames, attach the files themselves. The repo's tools keep using PIL to encode
   formats (`.webp`), never to decide anything.


### 5.11 Looking at an image without eyes — opencode

Agents in this repo cannot see. There is exactly one way to get a description of a rendered frame
without a human, and it is a local CLI on this device:

```bash
~/.opencode/bin/opencode run --model cauterlm/Kenari/hy4-flash:free \
  --file "game/images/tokens/tk aya neutral.png" \
  "Опиши кадр: сколько персонажей, во что одет, что на фоне, обрезана ли фигура краями. Без инструментов."
```

Rules for using it:

1. **It is a spot check, not a pipeline step.** The model is free and rate-limited; asking about
   every asset burns the budget and gets the whole tool shut off. One frame per batch, or the few
   frames a human actually doubted — never a loop over twenty files.
2. **Never let it gate a re-render on its own.** Its answer is a second opinion for a human, not a
   verdict. AGENTS §2.6 still applies: a person decides what gets redone.
3. **Always forbid tools in the prompt.** Without `без инструментов` / `do not run tools` it starts
   writing its own pixel-analysis Python instead of answering.
4. **Ask for facts, not taste.** "Сколько персонажей, обрезана ли фигура, что на фоне" gets a useful
   answer; "хорошая ли картинка" gets a confident guess.
5. **It lies sometimes** — it has called a broken layout fine and read a chat window as a game menu.
   Cross-check against the numbers from `qa.py` when both are available; when they disagree, the
   human decides.
6. **A contact sheet is cheaper than N requests.** `PIL` montage of a whole set into one PNG, then a
   single opencode call (or a single human glance) covers twelve files at once.


## 6. Asset conventions
### 6.1 Naming (this drives Ren'Py's automatic image definitions)

Ren'Py derives image names from filenames in `game/images/`, splitting on **spaces**.
Underscores do **not** split.

| File | Ren'Py image | Used as |
| --- | --- | --- |
| `bg classroom.png` | `bg classroom` | `scene bg classroom` |
| `bg classroom evening.png` | `bg classroom evening` | `scene bg classroom evening` |
| `aoi happy.png` | `aoi happy` | `show aoi happy` |
| `aoi sad.png` | `aoi sad` | `show aoi sad` |
| `cg aoi confession.png` | `cg aoi confession` | `scene cg aoi confession` |

Character tokens are lowercase first names (`aoi`, `ren`, `mika`). Emotions are the fixed set
`neutral happy sad angry surprised shy thinking` unless a scene needs something unusual — a sprite
set should cover the whole set so writers never hit a missing image.

### 6.2 Sizes and formats

- Backgrounds: **1920×1080** PNG.
- Character sprites: **1024×1536** PNG **with alpha**, transparent, single figure, no background.
- CGs: **1920×1080** PNG.
- Keep PNG (the engine handles it well); do not ship 8 MB of untouched 4K renders — downscale to
  the playing resolution before committing.

### 6.3 Sprite compositing

- Sprites land bottom-centre: `show aoi happy at center` with the image anchored so the feet sit on
  the bottom edge; define one `transform` per standard position in `game/script.rpy` or a shared
  `transforms.rpy` rather than hard-coding `xalign` per line.
- Transparent sprites sit over a background; never bake the background into the sprite.
- Use `layeredimage` only when a character needs swappable outfits across the same body — otherwise
  flat `<char> <emotion>.png` files are simpler and lint-friendly.
- Quick offline composite check before wiring into Ren'Py:
  `magick "bg classroom.png" <(magick sprite.png -resize x900 png:-) -gravity south -composite check.png`

### 6.4 Manifest

Every committed asset gets a row in `art/manifest.md`:

| file | prompt (style block abbreviated) | seed | model | lora(s) | steps/cfg | notes |
| --- | --- | --- | --- | --- | --- | --- |

Without this, a set that drifts can't be repaired: you cannot re-render "the same classroom, one
hour later" if the seed and prompt are gone.

## 7. Verification before you claim done

```bash
./run.sh lint                  # must be clean of errors
./run.sh                       # boots to main menu, no traceback.txt written
curl -s localhost:8188/system_stats | head -c 200    # ComfyUI is up
curl -s localhost:8188/models/loras                  # the LoRA you reference exists
```

Then check the actual behaviour, not just the exit code: open the scene you touched and confirm the
image resolves (a missing image shows Ren'Py's grey "not found" placeholder, and lint names it).

## 8. Current state

- Ren'Py 8.6.2 project scaffolded, boots, lints clean, GUI art generated at 1920×1080.
- **Novel #1 shipped: «Ночь фейерверков»** — six chapters, Russian, one branch, two endings. The
  story hub of §3.1 is built: `label start` lives in `game/shell/hub.rpy`, the story picker *is*
  the main menu (`game/shell/hub_screens.rpy`), and the novel is `game/stories/fireworks/`.
- ComfyUI is reachable and returns images; **both** model families verified end to end — Anima at
  1024², 1024×1536 and 1920×1080, QI2 Turbo (Q4 GGUF) at 1024² and 1920×1088 — plus sprite keying
  to RGBA (§5.5). Probe assets in `art/probes/`.
- Missing models listed in §5.4: no background/character LoRAs yet, no SeedVR2 upscaler, no SAM 3.1.
- **Novel #4 started: «Нож»** — `game/stories/yan/`, seven chapters and a prologue, Russian, ends on
  the market square where the first plan is made; part two is not written. Adds two rules that hold for the whole series from here on:
  **a background never contains people** (the positive prompt says the room is empty and the
  negative names every human noun — a sleeping figure once got into an empty izba and the frame was
  thrown away), and **the first-person narrator has no sprite** (Yan is only ever seen on a CG, as
  Jorn was in «Рацион»).
- The box this repository is built on carries **one checkpoint only**: Anima-Aesthetic v1.0 Q5_K_M in
  `~/ComfyUI-Shared/models/`, plus its Qwen encoder and VAE. QI2 is not installed here, and
  `GET /models/diffusion_models` does not list the Anima GGUF even though `UnetLoaderGGUF` loads it —
  check `/object_info/UnetLoaderGGUF`, not `/models`. Measured: **93 s** a 1280×720 background at 30
  steps (Lanczos'd to 1920×1080 afterwards, because 1920×1080 natively is outside Anima's range and
  costs 254 s), **24 s** a 768×1152 sprite at 8 steps turbo.

---

## 9. Novel #1 — «Ночь фейерверков»

Six chapters, one branch, two endings, Russian only. Everything in the story is generated; nothing
is sourced.

| fact | value |
| --- | --- |
| label | `story_fireworks` (`game/shell/hub.rpy`) |
| chapters | `game/stories/fireworks/ch1.rpy` … `ch6.rpy` |
| runtime | ~45-50 minutes at normal reading pace |
| branch | chapter 5, «идти» / «остаться» — sets `fw_ending` to `"boat"` / `"shore"` |
| endings | `persistent.ending_fireworks`, both end on the same quiet image |
| cast | `ren` `hinata` `kaede` `daichi` `mio`, all in yukata all night |
| assets | `game/images/fw/` (17 backgrounds, 37 sprites, 6 CGs), `game/audio/fw/` |

Rules specific to this novel:

- **One night, one outfit.** Every character stays in their festival yukata for all six chapters.
  Never generate an alternate outfit; the story does not allow time for one.
- **Darkness is the point, and it is graded.** Mean luminance ceilings live in `LUM_MAX` in
  `scripts/qa.py`: dusk and dawn frames up to 0.52, the festival night 0.46, the panic 0.34,
  everything else at night 0.30, and the two horror CGs 0.15. One global number would either
  bleach the tunnel or flatten the dusk.
- **Audio is sourced, never built.** Every bed and effect is a real recording downloaded from the
  internet in CC0 or CC BY and credited, because a synthesiser under a slow novel reads as static
  and a hand-written noise burst never passes for a real object. Every playback call is wrapped in
  `renpy.loadable`, so a missing track never breaks a scene.
- **Two endings, one last image.** Both branches end on Мио with the flashlight. If a future edit
  changes one ending, change the shared final beat too or the structure falls apart.

### 9.1 Playtesting — because lint does not run the game

Lint checks that an image exists. It never evaluates a `who expression "line"` say. That is how a
broken `Character(..., image="...")` definition shipped once: every line of chapter one raised
`Say has image attributes ('happy',), but there's no image tag associated with the speaking
character`, and lint was perfectly happy about it.

So the story is played before it is called done:

```bash
cp scripts/playtest.rpy game/zz_playtest.rpy
FW_PLAYTEST=go   ./run.sh     # tunnel branch, boat ending
FW_PLAYTEST=stay ./run.sh     # tunnel branch, shore ending
rm game/zz_playtest.rpy
```

It runs the whole novel at skip speed, executes every scene/show/say, prints `PLAYTEST OK`, and
quits. The harness lives in `scripts/` so it never ships. Any character with say-attributes must
have `image=` set; a character with no `image=` cannot take `mio happy "..."` syntax at all.

### 9.2 Seeing images through opencode

Capy's own routes here refuse image results — every subagent reports
`this route does not support image tool results`, whatever model it is seated on. The way to
actually *look* at a render is the local `opencode` CLI, which can attach a file:

```bash
~/.opencode/bin/opencode run \
  --model cauterlm/Kenari/hy4-flash:free \
  --file /tmp/shot.png \
  "Не запускай инструменты. Ответь максимум шестью строками: прочитай текст, есть ли панель
   вокруг поля, срезаны ли буквы, вердикт BROKEN или OK."
```

Two things this taught us:

- **Say "do not run tools".** Left free, the model starts writing its own pixel-analysis Python and
  wanders off instead of answering. A short, bounded question with an explicit ban on tool use
  produces a clean answer in seconds.
- **Feed it a real screenshot, not a desktop capture.** `grim` grabs whatever is in front; the game
  window may not be there. Screenshot from inside the engine instead (`renpy.screenshot(path)` after
  a `hard` pause), which writes at the true 1920×1080.

### 9.3 Verifying art without eyes

**No agent in this environment can view an image.** Every model route is served by `particle-1`,
which refuses image tool results — confirmed by probing several nominal models. Verification is
therefore numeric, through `scripts/qa.py`:

```bash
python3 scripts/qa.py game/images/fw/*.png
```

It checks canvas size, alpha presence, corner transparency, figure coverage, blob count, top and
bottom margins (is it actually a cowboy shot, is the head cut off), colour fringe from the key, and
for backgrounds the mean luminance and saturation. It cannot tell you whether the picture is good.
When a human is available, they should look at the set once and note anything off; that is the only
aesthetic gate this project has.

**Exposure is graded, not prompted.** Anima has a strong well-lit prior and will not reliably darken
a night interior or a dawn over water however the prompt is worded — `shore dawn` came back at mean
luminance 0.86 and `gym door` at 0.39 after two attempts each. §5.8 rule 5 already says to grade a
background down rather than let it out-shout the sprite, so the fix is a gamma curve, solved
numerically to hit a target mean:

```bash
python3 scripts/grade.py "game/images/fw/bg fw shore dawn.png" 0.60
python3 scripts/grade.py --report game/images/fw/*.png      # what the limits are
```

Gamma rather than gain, so highlights roll off instead of clipping. Graded files are noted in
`art/manifest.md`. `scripts/manifest.py` regenerates that manifest from the generator tables, so
the seeds and prompts in it can never drift from what actually ran.

**One trap worth remembering:** never write `import renpy` inside a `python:` block. The store's
`renpy` is the exports module; importing the package rebinds that name for the whole store and
every engine callback that then calls `renpy.pause`, `renpy.screenshot` or
`renpy.get_filename_line` fails with `AttributeError`. It looks exactly like an engine bug.

