"""Minimal ComfyUI HTTP client used by every art task in this project.

Import it, build an API-format graph dict, hand it to run(), get files back.
Nothing here touches the network beyond 127.0.0.1:8188 (the SSH tunnel to the
GPU box). See AGENTS.md section 5 for the node inventory and verified recipes.
"""

import json
import os
import time
import urllib.parse
import urllib.request
import uuid

BASE = "http://127.0.0.1:8188"


def _get(path):
    with urllib.request.urlopen(BASE + path, timeout=60) as r:
        return json.load(r)


def _post(path, payload):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def queue(graph, client_id=None):
    return _post("/prompt", {"prompt": graph, "client_id": client_id or str(uuid.uuid4())})


def wait(prompt_id, timeout=900, interval=2.0):
    """Block until the prompt finishes, return its history entry."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        hist = _get("/history/" + prompt_id)
        if prompt_id in hist:
            entry = hist[prompt_id]
            status = entry.get("status", {})
            if status.get("status_str") == "error":
                raise RuntimeError("comfy error: " + json.dumps(status)[:3000])
            return entry
        time.sleep(interval)
    raise TimeoutError("prompt %s did not finish in %ss" % (prompt_id, timeout))


def images(entry):
    """Flatten a history entry into [(filename, subfolder, type), ...]."""
    out = []
    for node in entry.get("outputs", {}).values():
        for img in node.get("images", []):
            out.append((img["filename"], img.get("subfolder", ""), img.get("type", "output")))
    return out


def download(filename, subfolder, dest, type_="output"):
    q = urllib.parse.urlencode({"filename": filename, "subfolder": subfolder, "type": type_})
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
    with urllib.request.urlopen(BASE + "/view?" + q, timeout=300) as r:
        data = r.read()
    with open(dest, "wb") as f:
        f.write(data)
    return dest


def upload(path, name=None, subfolder=""):
    """POST /upload/image as multipart, return the name ComfyUI stored it as."""
    name = name or os.path.basename(path)
    boundary = "----comfy" + uuid.uuid4().hex
    with open(path, "rb") as f:
        blob = f.read()
    body = b""
    for field, value in (("overwrite", "true"), ("type", "input"), ("subfolder", subfolder)):
        body += ("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n"
                 % (boundary, field, value)).encode()
    body += ("--%s\r\nContent-Disposition: form-data; name=\"image\"; filename=\"%s\"\r\n"
             "Content-Type: image/png\r\n\r\n" % (boundary, name)).encode()
    body += blob + b"\r\n"
    body += ("--%s--\r\n" % boundary).encode()
    req = urllib.request.Request(
        BASE + "/upload/image",
        data=body,
        headers={"Content-Type": "multipart/form-data; boundary=" + boundary},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r).get("name", name)


def run(graph, dest, timeout=1800):
    """Queue a graph, wait, download its first image to dest. Returns dest."""
    pid = queue(graph)["prompt_id"]
    entry = wait(pid, timeout=timeout)
    imgs = images(entry)
    if not imgs:
        raise RuntimeError("no images in output: " + json.dumps(entry)[:1500])
    return download(imgs[0][0], imgs[0][1], dest)


# ------------------------------------------------------------------- graphs

# The laptop set ships the Q5_K_M GGUF only, so the UNET loads through UnetLoaderGGUF
# when the name ends in .gguf; the 8 GB box can point this at the safetensors.
ANIMA_UNET = "anima-aesthetic-v1.0-Q5_K_M.gguf"
ANIMA_CLIP = "qwen_3_06b_base.safetensors"
ANIMA_VAE = "qwen_image_vae.safetensors"
ANIMA_TURBO_LORA = "anima-turbo-lora-v0.2.safetensors"


def anima(prompt, negative, width, height, seed, steps=8, cfg=1.0,
          sampler="euler", scheduler="simple", turbo=True, prefix="vn/fw", batch=1):
    """Anima-Aesthetic txt2img. turbo=True -> 8 steps at CFG 1 with the turbo LoRA."""
    g = {
        "1": ({"class_type": "UnetLoaderGGUF", "inputs": {"unet_name": ANIMA_UNET}}
              if ANIMA_UNET.endswith(".gguf") else
              {"class_type": "UNETLoader", "inputs": {"unet_name": ANIMA_UNET, "weight_dtype": "default"}}),
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": ANIMA_CLIP, "type": "stable_diffusion", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": ANIMA_VAE}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": prompt}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["2", 0], "text": negative}},
        "7": {"class_type": "EmptyLatentImage", "inputs": {"width": width, "height": height, "batch_size": batch}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["3", 0]}},
        "10": {"class_type": "SaveImage", "inputs": {"images": ["9", 0], "filename_prefix": prefix}},
    }
    model = ["1", 0]
    if turbo:
        g["4"] = {"class_type": "LoraLoaderModelOnly",
                  "inputs": {"model": ["1", 0], "lora_name": ANIMA_TURBO_LORA, "strength_model": 1.0}}
        model = ["4", 0]
    g["8"] = {"class_type": "KSampler", "inputs": {
        "model": model, "seed": seed, "steps": steps, "cfg": cfg,
        "sampler_name": sampler, "scheduler": scheduler,
        "positive": ["5", 0], "negative": ["6", 0],
        "latent_image": ["7", 0], "denoise": 1.0}}
    return g


# The box this repository is built on ships one SDXL-family checkpoint and no
# Anima UNET, so «Нож» renders through CheckpointLoaderSimple. See art/style.md,
# section «Новелла №4», for why the recipe and the artist-tag syntax changed.
SDXL_CKPT = "NoobAI-XL-v1.1.safetensors"


def checkpoint(prompt, negative, width, height, seed, steps=26, cfg=5.0,
               sampler="euler_ancestral", scheduler="karras", prefix="vn/yan",
               batch=1, ckpt=SDXL_CKPT):
    """SDXL-family txt2img through CheckpointLoaderSimple (NoobAI-XL at 26 steps / CFG 5)."""
    return {
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": ckpt}},
        "2": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": prompt}},
        "3": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": negative}},
        "4": {"class_type": "EmptyLatentImage", "inputs": {"width": width, "height": height, "batch_size": batch}},
        "5": {"class_type": "KSampler", "inputs": {
            "model": ["1", 0], "seed": seed, "steps": steps, "cfg": cfg,
            "sampler_name": sampler, "scheduler": scheduler,
            "positive": ["2", 0], "negative": ["3", 0],
            "latent_image": ["4", 0], "denoise": 1.0}},
        "6": {"class_type": "VAEDecode", "inputs": {"samples": ["5", 0], "vae": ["1", 2]}},
        "7": {"class_type": "SaveImage", "inputs": {"images": ["6", 0], "filename_prefix": prefix}},
    }


def chroma_key(image_name, prefix="vn/fw_keyed", tolerance=0.15, softness=0.12,
               despill=0.65, edge_width=3, matte_cleanup=0.1, foreground_recover=0.35,
               edge_decontaminate=0.75, edge_choke=0.08, matte_method="screen_matte",
               screen_mode="auto", output_mode="straight_rgba"):
    """VNCCSChromaKey: coloured plate -> straight RGBA."""
    return {
        "1": {"class_type": "LoadImage", "inputs": {"image": image_name}},
        "2": {"class_type": "VNCCSChromaKey", "inputs": {
            "image": ["1", 0], "tolerance": tolerance, "softness": softness,
            "despill_strength": despill, "edge_width": edge_width,
            "matte_cleanup": matte_cleanup, "foreground_recover": foreground_recover,
            "edge_decontaminate": edge_decontaminate, "edge_choke": edge_choke,
            "matte_method": matte_method, "screen_mode": screen_mode,
            "output_mode": output_mode, "use_sam3_recovery_mask": False}},
        "3": {"class_type": "SaveImage", "inputs": {"images": ["2", 0], "filename_prefix": prefix}},
    }
