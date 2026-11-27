#!/usr/bin/env bash
# Launch the game with the Ren'Py 8.6.2 SDK.
# Override the SDK location with RENPY_SDK=/path/to/sdk ./run.sh
set -euo pipefail

SDK="${RENPY_SDK:-$HOME/renpy-sdk}"
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

exec "$SDK/renpy.sh" "$PROJECT_DIR" "${@:-run}"
