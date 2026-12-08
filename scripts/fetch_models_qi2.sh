#!/usr/bin/env bash
# Qwen-Image 2.1 Turbo path — run this only on the 8 GB card.
#
# The QI2 UNET at Q4_K_M is 3.91 GiB and its int8 Qwen3-VL encoder is 10.23 GiB,
# so this pair wants the RTX 4060 Ti 8 GB box that AGENTS.md §5 documents, not a
# 4 GB laptop GPU: the encoder alone is two and a half times the VRAM budget and
# every step would stream ~10 GiB over PCIe.
set -uo pipefail

BASE="$HOME/ComfyUI-Shared/models"
STAGE="$BASE/_hf"
LOG="$BASE/_download.log"

mkdir -p "$BASE"/{diffusion_models,text_encoders,vae} "$STAGE"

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

hf_get unsloth/Qwen-Image-2.1-Turbo-GGUF \
    qwen-image-2.1-turbo-Q4_K_M.gguf \
    "$BASE/diffusion_models/qwen-image-2.1-turbo-Q4_K_M.gguf"

hf_get Comfy-Org/Qwen-Image-2.1 \
    vae/qwen_image_2.1_vae_bf16.safetensors \
    "$BASE/vae/qwen_image_2.1_vae_bf16.safetensors"

hf_get Stick9190/qwen3vl_8b_int8_convrot \
    qwen3vl_8b_int8_convrot.safetensors \
    "$BASE/text_encoders/qwen3vl_8b_int8_convrot.safetensors"

echo "=== $(date -u +%H:%M:%S) qi2 set finished" | tee -a "$LOG"
du -h "$BASE"/{diffusion_models,text_encoders,vae}/*.safetensors "$BASE"/diffusion_models/*.gguf 2>/dev/null | tee -a "$LOG"
