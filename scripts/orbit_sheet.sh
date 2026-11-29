#!/usr/bin/env bash
# Sample an angle-orbit clip every 0.3 s (0.6-3.3 s) into one labelled sheet, to pick the first clean
# ~20-30 degree frame (adapters/README.md, "Model routing by task").
#   bash scripts/orbit_sheet.sh <clip.mp4> <sheet.jpg>
#   then: ffmpeg -ss <t> -i <clip.mp4> -frames:v 1 <P-34x.png>
set -euo pipefail
clip="$1"; sheet="$2"
tmp="$(mktemp -d)"
ts="0.6 0.9 1.2 1.5 1.8 2.1 2.4 2.7 3.0 3.3"
for t in $ts; do ffmpeg -loglevel error -y -ss "$t" -i "$clip" -frames:v 1 -vf scale=320:320 "$tmp/$t.png"; done
/usr/local/bin/python3 - "$tmp" "$sheet" $ts <<'PY'
import sys
from PIL import Image, ImageDraw
tmp, sheet, ts = sys.argv[1], sys.argv[2], sys.argv[3:]
S = Image.new("RGB", (5 * 320, 2 * 320), "white")
d = ImageDraw.Draw(S)
for i, t in enumerate(ts):
    x, y = (i % 5) * 320, (i // 5) * 320
    S.paste(Image.open(f"{tmp}/{t}.png"), (x, y))
    d.rectangle([x, y, x + 60, y + 20], fill="black")
    d.text((x + 6, y + 4), f"{t}s", fill="white")
S.save(sheet, quality=85)
PY
rm -rf "$tmp"
echo "sheet: $sheet"
