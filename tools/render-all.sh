#!/usr/bin/env bash
# Full rebuild of one video project. Everything runs from the engine root, and the project's
# meta.json says which scenes to render, at what frame rate, into which output name.
#   1. draw the scored card into scene 0 — the gate, checked one last time before rendering
#   2. rebuild the mix (voice + bed + accents) with the project's audio/build_final.py
#   3. render each scene, in meta.json order, into <project>/renders/cut/
#   4. join them without re-encoding
#   5. mux the mix onto the picture
#   6. scan the finished file for a blank first frame, black frames and one-frame pops
#   7. cut frame 0 to <project>/thumbnail/thumbnail.jpg + thumbnail-square.jpg
# The thumbnail is scene 0, so it costs one crop of a file that already exists — the film is 20 s
# or 20 min and this step is the same either way. Step 1 is the engine's, not the template's: no
# film renders on a card under 90, and no film renders without the card it was scored on.
# Usage: bash tools/render-all.sh video-projects/<page>/<film>   (npm run render -- video-projects/<page>/<film>)
set -euo pipefail
cd "$(dirname "$0")/.."                       # engine root; every path below is relative to it

PROJ=${1:?usage: tools/render-all.sh video-projects/<page>/<film>}
PROJ=${PROJ%/}
[ -f "$PROJ/meta.json" ] || { echo "no meta.json in $PROJ" >&2; exit 1; }

# meta.json is the project's build contract: output name, frame rate, scene order
eval "$(python3 - "$PROJ" <<'PY'
import json, shlex, sys
m = json.load(open(f"{sys.argv[1]}/meta.json"))
print(f'OUT={shlex.quote(m["output"])}')
print(f'FPS={m["fps"]}')
print('SCENES=(' + ' '.join(shlex.quote(s) for s in m["scenes"]) + ')')
PY
)"

echo "== 1/7 card"
python3 tools/thumb_card.py "$PROJ"          # exits non-zero under the 90 gate; no card = a note

echo "== 2/7 mix"
python3 "$PROJ/audio/build_final.py"

echo "== 3/7 render ($FPS fps)"
mkdir -p "$PROJ/renders/cut"
: > "$PROJ/renders/cut/concat.txt"
for s in "${SCENES[@]}"; do
  echo "   $s"
  npx hyperframes render -c "$PROJ/compositions/$s.html" -o "$PROJ/renders/cut/$s.mp4" \
    --fps "$FPS" --quality high --video-frame-format png
  echo "file '$s.mp4'" >> "$PROJ/renders/cut/concat.txt"
done

echo "== 4/7 join"
ffmpeg -y -v error -f concat -safe 0 -i "$PROJ/renders/cut/concat.txt" -c copy "$PROJ/renders/cut/picture.mp4"

echo "== 5/7 mux"
ffmpeg -y -v error -i "$PROJ/renders/cut/picture.mp4" -i "$PROJ/audio/final-audio.wav" \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest \
  -movflags +faststart "$PROJ/renders/$OUT.mp4"

echo "== 6/7 check"
python3 tools/scan.py "$PROJ/renders/$OUT.mp4"

echo "== 7/7 thumbnail"
python3 tools/thumbs.py "$PROJ" export

echo "done: $PROJ/renders/$OUT.mp4  +  $PROJ/thumbnail/thumbnail.jpg"
