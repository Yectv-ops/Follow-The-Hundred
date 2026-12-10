#!/usr/bin/env bash
# Renders the Blender hero assets once (CLAUDE.md section 4) and writes assets/hero/{intro,sting}.mp4.
# Needs: python with `bpy` (pip install bpy) and ffmpeg. ~50 min intro + ~20 min sting on 4 CPU cores at 16 samples + motion blur.
# Usage: pipeline/render_hero.sh [intro|sting|all]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PY="${BPY_PYTHON:-python3}"
WHAT="${1:-all}"
export HERO_SAMPLES="${HERO_SAMPLES:-16}"
for name in intro sting; do
  [[ "$WHAT" == all || "$WHAT" == "$name" ]] || continue
  out="$(mktemp -d)"
  "$PY" "$ROOT/assets/hero/blender/hero.py" "$name" "$out"
  # composite the transparent frames onto the exact brand cream
  ffmpeg -loglevel error -y -f lavfi -i "color=c=0xF4EFE3:s=1920x1080:r=30" -framerate 30 -i "$out/frame_%04d.png" \
    -filter_complex "[0][1]overlay=shortest=1,format=yuv420p" -c:v libx264 -crf 16 -preset slow -movflags +faststart \
    "$ROOT/assets/hero/$name.mp4"
  rm -rf "$out"
  echo "wrote assets/hero/$name.mp4"
done
