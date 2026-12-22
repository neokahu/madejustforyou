#!/usr/bin/env python3
"""Product compare sheet for the frames gate (owner 2026-12-22: "all figures look different in each scene?").

  ~/.local/share/rea-video/.venv/bin/python scripts/pipeline/compare_sheet.py <build>

Crops each shot's "product_box" from its frame, scales every crop to the same height and lays them in one row
after the real product photo ("product_master"), labelled. Writes <build>/qa/PRODUCT-COMPARE.jpg. pipeline.py
refuses to leave "frames" without it, or when it is older than any frame. Needs Pillow (the rea-video venv has it).
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def res(build, p):
    a = os.path.join(build, p)
    return a if os.path.exists(a) else os.path.join(REPO, p)


def main(build):
    build = os.path.abspath(build)
    sl = json.load(open(os.path.join(build, "shotlist.json")))
    H = 520
    cells = [("REAL PRODUCT", Image.open(res(build, sl["product_master"])).convert("RGB"))]
    for s in sl["shots"]:
        box = s.get("product_box")
        if not box:
            continue
        cells.append((s["id"], Image.open(res(build, s["frame"])).convert("RGB").crop(tuple(box))))
    cells = [(l, im.resize((max(1, round(im.width * H / im.height)), H), Image.LANCZOS)) for l, im in cells]
    W = sum(im.width for _, im in cells) + 20 * (len(cells) + 1)
    sheet = Image.new("RGB", (W, H + 70), "white")
    d = ImageDraw.Draw(sheet)
    try:
        f = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28)
    except Exception:
        f = None
    x = 20
    for l, im in cells:
        sheet.paste(im, (x, 55))
        d.text((x, 12), l, fill="black", font=f)
        x += im.width + 20
    os.makedirs(os.path.join(build, "qa"), exist_ok=True)
    out = os.path.join(build, "qa", "PRODUCT-COMPARE.jpg")
    sheet.save(out, quality=90)
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
