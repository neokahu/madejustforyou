#!/usr/bin/env python3
"""MJ4U-003-C0 K06 owner-review rough cuts (role 06), 9:16 only.

Reuses the MJ4U-133-C0 rough-cut kit (marketing/facebook-ads/MJ4U-133-C0/edit-kit/rough.py) for the
timeline, moves, captions, encode and self-check, and overrides only what differs for this round:
  - output names  gatec/cuts/K06-<arm>-rough.mp4
  - caption style  round house style E4 (Arial Bold 76 px, white, 10 px black outline + soft shadow, no box)
  - end card       moving plate of the real artwork designs/K06.png + "Personalize yours" + logo (kit layout)
  - music          the MJ4U-133 25 s bed A (placeholder: the MJ4U-003 round bed is not chosen yet)
  - prepared stills: ST-2b with Bear's coat cooled/desaturated inside the print; shot-4 canvas (K06.png on 2048x3000)

Run from the repo root with a python that has Pillow + numpy + OpenCV (the rea-video venv):
  PY=~/.local/share/rea-video/.venv/bin/python3
  $PY marketing/facebook-ads/MJ4U-003-C0/K06/gatec/rough_k06.py prep
  $PY marketing/facebook-ads/MJ4U-003-C0/K06/gatec/rough_k06.py build
  $PY marketing/facebook-ads/MJ4U-003-C0/K06/gatec/rough_k06.py preview A 0 30 100
  $PY marketing/facebook-ads/MJ4U-003-C0/K06/gatec/rough_k06.py check
  $PY marketing/facebook-ads/MJ4U-003-C0/K06/gatec/rough_k06.py contact
Deterministic: no random input.
"""
import copy, hashlib, importlib.util, json, math, os, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
spec = importlib.util.spec_from_file_location("rough", ROOT / "marketing/facebook-ads/MJ4U-133-C0/edit-kit/rough.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)

RECIPE = HERE / "rough-recipe.json"
MEDIA = ROOT / "products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K06/gatec"
CUTS = MEDIA / "cuts"
PREP = CUTS / "_prep"
ART = ROOT / "products/suncatcher-dog-memorial/ads/MJ4U-003-C0/designs/K06.png"
MUSIC = ROOT / "products/MJ4U-133-family-wood-ornament/ads/MJ4U-133-C0/ROUGH-CUTS/_kit/music_bed_norm_25s.wav"

# ---------------------------------------------------------------- overrides
S = copy.deepcopy(K.SHARED)
S["caption"]["size"] = 76            # Gate A ruling 2026-11-28: 76 px in all 12 ads
S["caption"].pop("box", None)        # round house style E4 = outline + shadow (133's box was a 133 ruling)
S["out_dir"] = str(CUTS)
K.SHARED = S
K.OUT_DIR = CUTS
K.KIT_DIR = PREP
K.out_name = lambda r, arm: CUTS / f"K06-{arm['id']}-rough.mp4"
K.music_path = lambda dur: MUSIC

EC = {"text": "Personalize yours", "text_size": 76, "text_center_y": 322,      # kit layout, round caption size
      "logo": "library/brand/logo/lockup-horizontal.png", "logo_w": 560, "logo_center_y": 438,
      "logo_pill": {"pad_x": 28, "pad_y": 16, "rgba": [46, 40, 34, 150], "radius": 22},
      "fg_w": 1280, "panel_c_src": [1022, 1032], "panel_c_out": [540, 1080], "zoom": [1.0, 1.06],
      "bg_blur": 30, "bg_dim": 0.18, "fg_feather": 110, "dur_s": 2.5}


def endcard_file():
    key = hashlib.sha256((K.sha256(ART) + json.dumps(EC, sort_keys=True) + "k06v1").encode()).hexdigest()[:10]
    return PREP / f"endcard_K06_{key}_1080x1920_24fps.mkv"


def build_endcard(_render_rel=None):
    """Blurred, dimmed K06 artwork fills the frame; the sharp artwork (feathered top/bottom) sits centred on the
    panel; both push in 1.00 -> 1.06 about the panel centre; text + logo pill fixed on top (kit positions)."""
    out = endcard_file()
    if out.exists():
        return out
    PREP.mkdir(parents=True, exist_ok=True)
    W, H, FPS = K.W, K.H, K.FPS
    art = Image.open(ART).convert("RGB")
    bgs = max(W / art.width, H / art.height)
    bg = art.resize((round(art.width * bgs), round(art.height * bgs)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(EC["bg_blur"]))
    bg = Image.blend(bg, Image.new("RGB", bg.size, (0, 0, 0)), EC["bg_dim"])
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    fgs = EC["fg_w"] / art.width
    fg = art.resize((EC["fg_w"], EC["fg_w"]), Image.LANCZOS).convert("RGBA")
    f = EC["fg_feather"]
    m = Image.new("L", fg.size, 0)
    ImageDraw.Draw(m).rectangle((0, f, fg.width, fg.height - f), fill=255)
    fg.putalpha(m.filter(ImageFilter.GaussianBlur(f / 2)))
    txt, _ = K.text_block([EC["text"]], EC["text_size"], EC["text_center_y"])
    logo = Image.open(ROOT / EC["logo"]).convert("RGBA")
    lh = round(logo.height * EC["logo_w"] / logo.width)
    logo = logo.resize((EC["logo_w"], lh), Image.LANCZOS)
    pill = EC["logo_pill"]
    lock = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lx, ly = (W - EC["logo_w"]) // 2, round(EC["logo_center_y"] - lh / 2)
    ImageDraw.Draw(lock).rounded_rectangle((lx - pill["pad_x"], ly - pill["pad_y"], lx + EC["logo_w"] + pill["pad_x"], ly + lh + pill["pad_y"]),
                                           pill["radius"], fill=tuple(pill["rgba"]))
    lock.alpha_composite(logo, (lx, ly))
    n = K.fr(EC["dur_s"])
    ax, ay = EC["panel_c_out"]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "ffv1", "-pix_fmt", "rgb24", str(out)], stdin=subprocess.PIPE)
    for i in range(n):
        z = K.lerp(*EC["zoom"], K.ease(i / max(1, n - 1), "smooth"))
        # background zoom about the panel anchor
        fr = bg.transform((W, H), Image.AFFINE, (1 / z, 0, ax - ax / z, 0, 1 / z, ay - ay / z), resample=Image.BICUBIC).convert("RGBA")
        # sharp artwork: panel centre stays on the anchor
        s = fgs * z
        spr = art.resize((round(art.width * s), round(art.height * s)), Image.LANCZOS).convert("RGBA")
        spr.putalpha(fg.getchannel("A").resize(spr.size, Image.BICUBIC))
        px = round(ax - EC["panel_c_src"][0] * s)
        py = round(ay - EC["panel_c_src"][1] * s)
        K._paste(fr, spr, px, py)
        fr.alpha_composite(lock)
        fr.alpha_composite(txt)
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    print("end card:", out.name, n, "frames")
    return out


K.build_endcard = build_endcard


# ---------------------------------------------------------------- prepared stills
def prep():
    PREP.mkdir(parents=True, exist_ok=True)
    # 1) ST-2b: Bear's coat reads chocolate-brown (05 flag). Cool + desaturate the dark warm pixels inside the
    #    print only (print rectangle x 148-1380, y 888-1872); the red collar (saturated, brighter) and the green
    #    grass (hue outside 0-45 deg) are kept out of the mask.
    im = Image.open(MEDIA / "ff/ST-2b.png").convert("RGB")
    rgb = np.array(im).astype(np.float32)
    hsv = np.array(im.convert("HSV")).astype(np.float32)
    h, s, v = hsv[..., 0] * 360 / 255, hsv[..., 1] / 255, hsv[..., 2] / 255
    m = ((h < 45) | (h > 340)) & (v < 0.42) & (s > 0.12) & (s < 0.75)
    box = np.zeros_like(m); box[888:1872, 148:1380] = True
    m = (m & box).astype(np.uint8) * 255
    import cv2
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    mf = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 3)[..., None]
    lum = (rgb @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
    cool = np.concatenate([lum * 0.80, lum * 0.84, lum * 0.92], axis=2)   # near-neutral, slightly blue-black
    out = rgb * (1 - mf) + cool * mf
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(PREP / "ST-2b-coatfix.png")
    Image.fromarray(m).save(PREP / "ST-2b-coatfix-mask.png")
    # 2) shot-4 canvas: the export untouched at (0,0) on 2048x3000; rows 2048-3000 = PIL extension of the
    #    bright sill (mean of the last 8 rows, blended into a stretched + blurred copy of the bottom 300 rows).
    art = Image.open(ART).convert("RGB")
    A = np.array(art).astype(np.float32)
    ext_h = 3000 - art.height
    streak = np.repeat(A[-8:].mean(axis=0, keepdims=True), ext_h, axis=0)
    stretched = np.array(art.crop((0, art.height - 300, art.width, art.height)).resize((art.width, ext_h), Image.BICUBIC)
                         .filter(ImageFilter.GaussianBlur(40))).astype(np.float32)
    ramp = np.clip(np.arange(ext_h) / 260.0, 0, 1)[:, None, None]
    ext = streak * (1 - ramp) + stretched * ramp
    ext = Image.fromarray(np.clip(ext, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))
    canvas = Image.new("RGB", (art.width, 3000))
    canvas.paste(ext, (0, art.height))
    canvas.paste(art, (0, 0))      # export pixels exact
    canvas.save(PREP / "K06-shot4-canvas.png")
    print("prep done:", PREP)


def contact_per_shot():
    """one frame per shot (the frame at the middle of each shot), aspect kept, both arms."""
    r = K.load_recipe(RECIPE)
    for k, a in r["_arms"].items():
        path = K.out_name(r, a)
        picks = [((e["f0"] + e["f1"]) // 2, e["seg"], e["start_s"], e["end_s"]) for e in a["tl"]]
        tw, th = 270, 480
        sel = "+".join(f"eq(n\\,{n})" for n, *_ in picks)
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"select={sel},scale={tw}:{th}", "-fps_mode", "passthrough",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        sheet = Image.new("RGB", (len(picks) * tw, th + 40), (20, 20, 20))
        for i, (n, seg, s0, s1) in enumerate(picks):
            buf = p.stdout.read(tw * th * 3)
            sheet.paste(Image.frombuffer("RGB", (tw, th), buf, "raw", "RGB", 0, 1).copy(), (i * tw, 0))
            ImageDraw.Draw(sheet).text((i * tw + 6, th + 8), f"{seg} {s0:.2f}-{s1:.2f}  f{n}", font=K.font(S["caption"]["font"], 17), fill=(255, 230, 120))
        p.wait()
        outp = path.with_name(path.stem + "-contact.jpg")
        sheet.save(outp, quality=88)
        print("wrote", outp)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "-h"
    if cmd == "prep":
        prep()
    elif cmd == "build":
        K.build(RECIPE)
    elif cmd == "preview":
        d = Path(os.environ.get("ROUGH_PREVIEW_DIR", "/tmp/rough-preview")); d.mkdir(parents=True, exist_ok=True)
        K.build(RECIPE, [sys.argv[2]], [int(x) for x in sys.argv[3:]], preview_dir=d)
        print("preview frames in", d)
    elif cmd == "check":
        K.check(RECIPE)
    elif cmd == "contact":
        contact_per_shot()
        K.contact(RECIPE)
    else:
        print(__doc__)
