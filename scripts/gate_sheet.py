#!/usr/local/bin/python3
"""Labelled contact sheet of every candidate image in a reference folder (skips _rejected/, checks, sheets).

  /usr/local/bin/python3 scripts/gate_sheet.py <refs-dir> <out.jpg> [cols]
"""
import os, sys
from PIL import Image, ImageDraw

SKIP = ("check", "sheet", "GATE-B")


def main(a):
    d, out = a[0], a[1]
    cols = int(a[2]) if len(a) > 2 else 6
    files = sorted(f for f in os.listdir(d)
                   if f.lower().endswith((".png", ".jpg")) and not any(s in f for s in SKIP))
    H = 420
    tiles = []
    for f in files:
        im = Image.open(os.path.join(d, f)).convert("RGB")
        im = im.resize((max(1, int(im.width * H / im.height)), H))
        tiles.append((f, im))
    W = max(t.width for _, t in tiles)
    rows = (len(tiles) + cols - 1) // cols
    S = Image.new("RGB", (cols * W, rows * (H + 26)), "white")
    dr = ImageDraw.Draw(S)
    for i, (f, im) in enumerate(tiles):
        x, y = (i % cols) * W, (i // cols) * (H + 26)
        S.paste(im, (x + (W - im.width) // 2, y))
        dr.text((x + 6, y + H + 6), os.path.splitext(f)[0], fill="black")
    S.save(out, quality=85)
    print(f"{out}: {len(tiles)} images")


if __name__ == "__main__":
    main(sys.argv[1:])
