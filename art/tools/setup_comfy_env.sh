#!/usr/bin/env bash
# Build a working ComfyUI python environment for the laptop with uv.
#
# The standalone install shipped an interpreter (standalone-env) that has no torch
# at all, so nothing runs. This creates a normal venv next to it, installs the
# cu130 torch trio the install manifest pins, then ComfyUI's own requirements and
# the gguf module that the GGUF loader needs. Torch stays on cu130 because
# uv would otherwise pick a PyPI wheel without CUDA.
set -euo pipefail

INST="$HOME/ComfyUI-Installs/ComfyUI"
VENV="$INST/venv"
PY="$VENV/bin/python"
CONS="$INST/constraints-torch.txt"

cat >"$CONS" <<'EOF'
torch==2.12.1+cu130
torchvision==0.27.1+cu130
torchaudio==2.11.0+cu130
EOF

uv venv --python 3.13 "$VENV"
uv pip install --python "$PY" \
    --extra-index-url https://download.pytorch.org/whl/cu130 \
    torch==2.12.1+cu130 torchvision==0.27.1+cu130 torchaudio==2.11.0+cu130

uv pip install --python "$PY" -c "$CONS" \
    --extra-index-url https://download.pytorch.org/whl/cu130 \
    -r "$INST/ComfyUI/requirements.txt"

uv pip install --python "$PY" gguf

if [ ! -d "$INST/ComfyUI/custom_nodes/ComfyUI-GGUF" ]; then
    git clone --depth 1 https://github.com/city96/ComfyUI-GGUF \
        "$INST/ComfyUI/custom_nodes/ComfyUI-GGUF"
fi
uv pip install --python "$PY" -c "$CONS" \
    --extra-index-url https://download.pytorch.org/whl/cu130 \
    -r "$INST/ComfyUI/custom_nodes/ComfyUI-GGUF/requirements.txt"

"$PY" - <<'PYCHECK'
import torch, gguf
print("torch", torch.__version__, "cuda available:", torch.cuda.is_available())
print("cuda build:", torch.version.cuda)
print("gguf", getattr(gguf, "__version__", "ok"))
PYCHECK
echo "ENV READY"
