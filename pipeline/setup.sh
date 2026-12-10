#!/usr/bin/env bash
# One-time setup on a fresh cloud machine. Safe to re-run.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
python3 -m pip install -q -r "$ROOT/pipeline/requirements.txt"
(cd "$ROOT/remotion" && npm ci --silent)
command -v ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
for v in ELEVEN_KEY; do [[ -n "${!v:-}" ]] || echo "WARNING: \$$v is not set (needed for narration)"; done
echo "setup ok"
