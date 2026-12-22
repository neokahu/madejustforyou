#!/usr/bin/env python3
"""Red-box scale plate for PFN-COUPLE-C0 (adapters/README.md "Scale plate" rows; NBP grows small boxes, so a box
under 30% of the frame width is placed in a crop where it is ~45% of the crop width, then pasted back feathered).
Runs NO model. Pillow: ~/.local/share/rea-video/.venv/bin/python

  redbox.py draw  <shot> <ax0> <ay0> <ax1> <ay1> <cx> <base_y>
      anchor box measured on frames/FF-<shot>-v3-s1.png; (cx, base_y) = where the product's base centre sits.
      Red box width = mean(size_ratio) x anchor width; height from the product's aspect. Writes refs/RB-<shot>.jpg,
      _build/RB-<shot>.json (geometry), lists RB-<shot>.jpg in shotlist refs (red_box: true, product: false),
      and writes the pass-2 job _build/FF-<shot>-v3-s2.json.
  redbox.py paste <shot>
      frames/FF-<shot>-v3-s2.png (the placed crop) -> scaled back into the crop rectangle with a 40 px feather over
      frames/FF-<shot>-v3-s1.png -> frames/FF-<shot>-v3.png. Then measure product_box / anchor_box on it.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RREL = "products/photofigure-figurine/ads/PFN-COUPLE-C0/refs/"
SKIN = ("natural skin texture with visible pores, fine lines around the eyes, small catchlights in both eyes, "
        "real everyday people, not models")
# product refs: (file, width/height of the product in that image, how it sits)
PRODUCT = {
    "held": ("couple-figure-front-1280.jpg", 0.47, "standing upright on her open palm, its white round base resting on her palm"),
    "box": ("PLATE-BOX-FLAT-1280.jpg", 1.35, "the whole open box with its open cover, lying flat"),
}
KIND = {"CPA-1a": "held", "CP-4": "held", "CP-5": "held", "CP-6": "held", "CP-3b": "box", "CP-7": "box"}


def sl():
    return json.load(open(os.path.join(B, "shotlist.json")))


def shot(d, sid):
    return next(s for s in d["shots"] if s["id"] == sid)


def draw(sid, ax0, ay0, ax1, ay1, cx, base_y):
    d = sl(); s = shot(d, sid)
    lo, hi = s["size_ratio"]
    kind = KIND[sid]
    pfile, aspect, sits = PRODUCT[kind]
    aw = ax1 - ax0
    # box shots: size_ratio is for the box body; the red box holds body + open cover (about 2.05x the body width)
    ratio = float(os.environ.get("RATIO", (lo + hi) / 2))
    assert lo <= ratio <= hi, "RATIO must sit inside the shot size_ratio"
    w = ratio * aw * (2.05 if kind == "box" else 1.0)
    # NBP grows red boxes (adapters README, Nano Banana Pro notes): draw smaller by DRAWSCALE; the product is
    # MEASURED on the result against size_ratio, never resized by hand.
    w *= float(os.environ.get("DRAWSCALE", 1.0))
    h = w / aspect
    x0, x1 = cx - w / 2, cx + w / 2
    y1 = base_y if kind == "held" else base_y + h / 2
    y0 = y1 - h
    src = Image.open(os.path.join(B, f"frames/FF-{sid}-v3-s1.png")).convert("RGB")
    W, H = src.size
    crop = (0, 0, W, H)
    if w < 0.30 * W and not os.environ.get("NOCROP"):  # NBP grows small boxes: place inside a 9:16 crop where the box is ~45% of the width
        cw = min(W, w / 0.45); ch = min(H, cw * 16 / 9); cw = ch * 9 / 16
        ccx, ccy = (x0 + x1) / 2, (y0 + y1) / 2
        l = min(max(0, ccx - cw / 2), W - cw); t = min(max(0, ccy - ch / 2), H - ch)
        crop = (round(l), round(t), round(l + cw), round(t + ch))
    im = src.crop(crop)
    box = (x0 - crop[0], y0 - crop[1], x1 - crop[0], y1 - crop[1])
    ImageDraw.Draw(im).rectangle(box, outline=(255, 0, 0), width=max(4, round(im.width / 250)))
    im.thumbnail((1280, 1280), Image.LANCZOS)
    rb = f"RB-{sid}{os.environ.get('SUF', '')}.jpg"
    im.save(os.path.join(B, "refs", rb), quality=90)
    json.dump({"crop": crop, "redbox_frame_px": [x0, y0, x1, y1], "anchor_box": [ax0, ay0, ax1, ay1],
               "planned_ratio": ratio}, open(os.path.join(B, "_build", f"RB-{sid}.json"), "w"), indent=1)
    d["refs"] = [r for r in d["refs"] if r["file"] != "refs/" + rb] + [{
        "file": "refs/" + rb, "red_box": True, "product": False,
        "shows": f"pass-1 scene of {sid} (crop {crop}) with a red rectangle drawn at the product's planned true size "
                 f"(ratio {ratio:.2f} x anchor: {s.get('anchor')}); no product inside"}]
    json.dump(d, open(os.path.join(B, "shotlist.json"), "w"), indent=1, ensure_ascii=False)
    lines = [f"Using Image 1 as the background and composition reference and Image 2 as the exact product, place the "
             f"{'figurine' if kind == 'held' else 'open gift box with the figurine inside'} from Image 2 exactly inside the "
             f"red rectangle in Image 1, filling the rectangle edge to edge and no larger, {sits}. Copy it exactly and "
             f"unchanged; it is a hand-painted resin statue, never real people; its clothes belong only to the figurine.",
             "Staging: " + s["staging"] + ".", "Size: " + s["size"] + ".", "Light: " + s["light"] + "."]
    if s.get("people"):
        lines += ["She wears her dusty-pink cardigan over a white top and he wears his charcoal knit sweater.", SKIN + "."]
    lines.append("Remove the red rectangle completely. Keep everything else in Image 1 unchanged. No text.")
    job = {"kind": "image", "model": "nano-banana-pro", "server": "business", "resolution": "2k", "aspect_ratio": "9:16",
           "shot": sid, "method": "red-box", "pass": "place", "prompt": " ".join(lines),
           "reference_images": ["@file:" + RREL + rb, "@file:" + RREL + pfile]}
    jf = os.path.join(B, "_build", f"FF-{sid}-v3-s2{os.environ.get('SUF', '')}.json")
    json.dump(job, open(jf, "w"), indent=1, ensure_ascii=False)
    print(f"{rb}: box {w:.0f}x{h:.0f}px in crop {crop}; job {os.path.basename(jf)} ({len(job['prompt'].split())} words)")


def paste(sid):
    g = json.load(open(os.path.join(B, "_build", f"RB-{sid}.json")))
    base = Image.open(os.path.join(B, f"frames/FF-{sid}-v3-s1.png")).convert("RGB")
    c = g["crop"]
    placed = Image.open(os.path.join(B, f"frames/FF-{sid}-v3-s2.png")).convert("RGB").resize((c[2] - c[0], c[3] - c[1]), Image.LANCZOS)
    if tuple(c) == (0, 0) + base.size:
        out = placed
    else:
        m = Image.new("L", placed.size, 0)
        ImageDraw.Draw(m).rectangle((40, 40, placed.width - 40, placed.height - 40), fill=255)
        m = m.filter(ImageFilter.GaussianBlur(20))
        out = base.copy(); out.paste(placed, (c[0], c[1]), m)
    out.save(os.path.join(B, f"frames/FF-{sid}-v3.png"))
    print(f"frames/FF-{sid}-v3.png")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "draw":
        draw(a[1], *[float(v) for v in a[2:8]])
    else:
        paste(a[1])
