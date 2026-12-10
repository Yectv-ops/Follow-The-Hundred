#!/usr/bin/env bash
# Render an episode with Remotion, then mix audio to -14 LUFS.
#   pipeline/render.sh <slug> long|short|thumb [out_dir]
# Uses work/<slug>/episode.built.json if present (after eleven.py narrate), else episode.json.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SLUG="$1"; KIND="$2"; OUT="${3:-$ROOT/work/$SLUG/out}"
mkdir -p "$OUT"
EP="$ROOT/work/$SLUG/episode.built.json"; [[ -f "$EP" ]] || EP="$ROOT/work/$SLUG/episode.json"
[[ "$KIND" == short ]] && { S="$ROOT/work/$SLUG/short.built.json"; [[ -f "$S" ]] && EP="$S"; }
PROPS="$(mktemp --suffix=.json)"
python3 -c "import json,sys; print(json.dumps({'ep': json.load(open(sys.argv[1]))}))" "$EP" > "$PROPS"
cd "$ROOT/remotion"
case "$KIND" in
  long)  npx remotion render LongVideo "$OUT/raw_long.mp4" --props="$PROPS" --gl=swangle ;;
  short) npx remotion render Short "$OUT/raw_short.mp4" --props="$PROPS" --gl=swangle ;;
  thumb) npx remotion still Thumbnail "$OUT/thumbnail.png" --props="$PROPS" --gl=swangle; exit 0 ;;
esac
python3 "$ROOT/pipeline/sfx.py" plan "$SLUG" >/dev/null
AUDIO="$(python3 -c "import json,sys; print(json.load(open(sys.argv[1])).get('audio',''))" "$EP")"
if [[ -n "$AUDIO" ]]; then
  python3 "$ROOT/pipeline/mix.py" "$OUT/raw_$KIND.mp4" "$ROOT/remotion/public/$AUDIO" "$OUT/$KIND.mp4" \
    ${MUSIC:+--music "$MUSIC"} $( [[ -f "$ROOT/work/$SLUG/sfx.json" ]] && echo --sfx "$ROOT/work/$SLUG/sfx.json" )
else
  cp "$OUT/raw_$KIND.mp4" "$OUT/$KIND.mp4"
fi
echo "done: $OUT/$KIND.mp4"
