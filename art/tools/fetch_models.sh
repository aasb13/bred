#!/usr/bin/env bash
# The BRED model set for this laptop: a 4 GB RTX 3050 Laptop GPU and 38 GB RAM.
#
# Weights that fit the card: Anima-Aesthetic v1.0 as a Q5_K_M GGUF (1.45 GiB), its
# Qwen3 0.6B text encoder (1.11 GiB, already the small one Anima was trained with),
# the Qwen-Image VAE (0.24 GiB) and the turbo LoRA (0.14 GiB) — about 2.9 GiB in
# total, which leaves the 4 GB budget room for latents and attention at 1024x1536.
# The Qwen-Image 2.1 path is NOT here: its int8 text encoder alone is 10.2 GiB, so
# that path belongs to the 8 GB box (see fetch_models_qi2.sh).
set -uo pipefail

BASE="$HOME/ComfyUI-Shared/models"
STAGE="$BASE/_hf"
LOG="$BASE/_download.log"

mkdir -p "$BASE"/{diffusion_models,text_encoders,loras,vae} "$STAGE"

hf_get() {  # hf_get <repo> <path in repo> <target file>
    local repo="$1" remote="$2" target="$3"
    if [ -s "$target" ]; then
        echo "skip $(basename "$target") (exists, $(du -h "$target" | cut -f1))" | tee -a "$LOG"
        return 0
    fi
    echo "=== $(date -u +%H:%M:%S) $(basename "$target") <- $repo" | tee -a "$LOG"
    if hf download "$repo" "$remote" --local-dir "$STAGE" >>"$LOG" 2>&1; then
        mv -f "$STAGE/$remote" "$target" && echo "done $(basename "$target") $(du -h "$target" | cut -f1)" | tee -a "$LOG"
    else
        echo "FAILED $(basename "$target")" | tee -a "$LOG"
    fi
}

# 2B UNET as a 4-bit-and-a-half GGUF, loaded with UnetLoaderGGUF
hf_get Abiray/Anima-aesthetic-v1.0-GGUF \
    anima-aesthetic-v1.0-Q5_K_M.gguf \
    "$BASE/diffusion_models/anima-aesthetic-v1.0-Q5_K_M.gguf"

# Anima's own text encoder: Qwen3 0.6B base, converted for ComfyUI
hf_get circlestone-labs/Anima \
    split_files/text_encoders/qwen_3_06b_base.safetensors \
    "$BASE/text_encoders/qwen_3_06b_base.safetensors"

hf_get circlestone-labs/Anima \
    split_files/vae/qwen_image_vae.safetensors \
    "$BASE/vae/qwen_image_vae.safetensors"

hf_get watanbe4112/Anima_Turbo_LoRA \
    anima-turbo-lora-v0.2.safetensors \
    "$BASE/loras/anima-turbo-lora-v0.2.safetensors"

echo "=== $(date -u +%H:%M:%S) laptop set finished" | tee -a "$LOG"
du -h "$BASE"/diffusion_models/* "$BASE"/text_encoders/* "$BASE"/vae/* "$BASE"/loras/* 2>/dev/null | tee -a "$LOG"
