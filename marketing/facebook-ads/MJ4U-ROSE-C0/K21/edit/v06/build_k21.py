#!/usr/bin/env python3
"""MJ4U-ROSE-C0 K21 final cuts (role 06): 9:16 and per-shot re-framed 4:5, arms A (H17) and B (H19).

Built the MJ4U-003 C0 way (K09 cine look, approved 2026-12-03): the MJ4U-133 edit kit
(marketing/facebook-ads/MJ4U-133-C0/edit-kit/rough.py) does timeline, edit moves, house captions, encode and the
measured self-check; MJ4U-003's caption_zones.py places every card in TOP / LOWER by face + product detection,
music_bed.py makes the bed, reframe_45.py makes the 4:5. This file only adds what the ROSE round needs:
  - names: ad keys per README §4a, outputs in products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/cuts/
  - "grade" on a segment (per-channel gain, gamma, saturation; HA daylight nightstand graded toward 3b)
  - the dome is protected from captions by "caption_protect" / "caption_protect_keys" (time-keyed rects); the
    suncatcher SIFT detector in caption_zones is switched off (it matches MJ4U-003 designs, not this product)
  - edit-built vase card text for hook A (PIL, handwriting font, composited on the generated blank card)
  - real-photo plate (v03: designs/K21.png, the owner's 2048 px photo; v01-v02: refs/product/P-HERO.png) for the
    craft macro (4a), the names close-up (4b) and the end card: the sharp photo clear of the caption band, over a
    blurred, dimmed enlargement of itself, rendered per frame at <= 1.0 output px per photo px (no upscale); this is
    the only place the real artwork appears
  - check2: README §2a caption rules, duplicate-frame scan, names-on-screen frames, safe zones, recipe.md

Run from the repo root with the rea-video venv (Pillow, numpy, OpenCV):
  PY=~/.local/share/rea-video/.venv/bin/python3
  $PY marketing/facebook-ads/MJ4U-ROSE-C0/K21/edit/build_k21.py prep|build|check|contact|r45|recipe
  $PY ... preview A <frame> [<frame> ...]
Deterministic: no random input. Tool: Python 3 + Pillow + numpy + OpenCV + ffmpeg 7 (free text for the recipe).
"""
import copy, hashlib, importlib.util, json, os, re, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
M003 = ROOT / "marketing/facebook-ads/MJ4U-003-C0"
spec = importlib.util.spec_from_file_location("rough", ROOT / "marketing/facebook-ads/MJ4U-133-C0/edit-kit/rough.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)

RECIPE = HERE / "k21-recipe.json"
MEDIA = ROOT / "products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21"
CUTS = MEDIA / "cuts"
PREP = CUTS / "_prep"
PHOTO = ROOT / "products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/designs/K21.png"   # v03: owner full-res photo (v01-v02: refs/product/P-HERO.png)

S = copy.deepcopy(K.SHARED)
S["caption"]["size"] = 76            # round standard (BRIEF Gate A): 76 px house style
S["caption"].pop("box", None)        # outline + soft shadow, no box (MJ4U-003 E4 house style)
S["out_dir"] = str(CUTS)
K.SHARED = S
K.OUT_DIR = CUTS
K.KIT_DIR = PREP


def _ver():
    return json.loads(RECIPE.read_text())["version"]


K.out_name = lambda r, arm: CUTS / f"{arm['ad_key']}_916_{r['version']}.mp4"

# ---------------------------------------------------------------- grade
_base = K.Segment.base


def grade(im, g):
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255.0
    a = np.clip(a * np.array(g.get("gain", [1, 1, 1]), np.float32), 0, 1) ** g.get("gamma", 1.0)
    if g.get("sat", 1.0) != 1.0:
        lum = (a @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
        a = lum + (a - lum) * g["sat"]
    if g.get("lift"):
        a = a * (1 - g["lift"]) + g["lift"]
    return Image.fromarray(np.clip(a * 255 + 0.5, 0, 255).astype(np.uint8))


def base(self, i):
    im = _base(self, i)
    g = self.spec.get("grade")
    if not g:
        return im
    if self.type == "still":
        if getattr(self, "_graded_src", None) is not im:
            self._graded_src, self._graded = im, grade(im, g)
        return self._graded
    return grade(im, g)


K.Segment.base = base

# ---------------------------------------------------------------- real-photo plate (4a, 4b, end card)
# v03: the owner's full-resolution photo designs/K21.png (2048 x 2048, lit; same design as the old 654 px P-HERO).
# Every real-photo frame is rendered from the photo per frame (2x supersample, then one LANCZOS downscale), never
# above 1.0 output px per photo px: no upscale anywhere. Photo landmarks (photo px, measured 2026-12-20 on a 20 px
# grid): dome glass top y 44 · note "I MET YOU".."I'M KEEPING YOU" y 418-695, x 760-1300 · printed couple y 790-1500 ·
# "FOREVER YOURS" y 1505-1650 · names "William & Sophia" y 1663-1722, x 815-1228 (413 px) · base bottom y 2000.
NAMES_BOTTOM = (1021.5, 1722)        # photo px: the push anchor that keeps the names fixed on screen
EC = {"text": "Personalize yours", "text_size": 76, "text_center_y": 322,
      "logo": "library/brand/logo/lockup-horizontal.png", "logo_w": 560, "logo_center_y": 438,
      "logo_pill": {"pad_x": 28, "pad_y": 16, "rgba": [46, 40, 34, 150], "radius": 22},
      # v03: whole photo 840 px wide (0.410 out px per photo px, 0.435 at the 1.06 end), names bottom held at y 1236
      # (Meta bottom 35 % starts at 1248), dome top 524 -> 506 (logo pill ends at 488). Top feather 10 px: the dome
      # top is only 44 photo px under the photo edge.
      "fg_w": 840, "panel_c_src": list(NAMES_BOTTOM), "panel_c_out": [540, 1236], "zoom": [1.0, 1.06],
      "bg_blur": 34, "bg_dim": 0.40, "fg_feather": [36, 10, 36, 36], "dur_s": 3.0}
EC_SS = 2            # v02: end card rendered at 2x, linear push (07 S3: v01's smooth push stepped at f837/f838)
# 4:5 end card (1080x1350): text and logo as v02; whole photo 990 px wide (0.483 -> 0.512), names bottom held at
# y 1188 (bottom 10 % starts at 1215), dome top 386 -> 328 (logo pill ends at 312).
EC45 = {"text_center_y": 150, "logo_center_y": 262, "fg_w": 990, "panel_c_out": [540, 1188]}

# v03 real-photo shots, rendered to lossless clips in cuts/_prep (the kit plays them as clips with no added move).
# crop = photo px (x0, y0, x1, y1); fg_w = crop width on screen at z = 1; c_src (crop px) sits on c_out (output px),
# c_out runs linearly from its first to its second value, zoom about c_out runs linearly; feather (l, t, r, b) px.
PHOTO_SHOTS = {
    # 4a craft macro (restored): between the note and "FOREVER", no lettering in frame. 1.00 out px per photo px
    # (native), plate y 470-1250 (C3 LOWER card from 1313 stays clear), lateral pan right 65 px = 6 % of the width
    # (shot list K21-4a). The same clip serves the 4:5 (window y0 285: plate 4:5 y 185-965, low card from 1030).
    "4a": {"file": "K21-4a-plate-v03.mkv", "crop": (360, 712, 1680, 1492), "fg_w": 1320, "c_src": [625, 390],
           "c_out": [[540, 860], [475, 860]], "zoom": [1.0, 1.0], "feather": [36, 36, 36, 36]},
    # 4b names: note, couple, "Forever Yours", names, full width (0.527 -> 0.559 out px per photo px). Push 1.00 ->
    # 1.06 about the names bottom, held at y 1236 (out of Meta's bottom 35 %). Plate top 514 -> 470 (C4 TOP box ends
    # at 464); the note starts 66 photo px under the plate top (feather 18 px, fully opaque on the note).
    "4b": {"file": "K21-4b-plate-v05.mkv", "crop": (0, 352, 2048, 2048), "fg_w": 1080, "c_src": [1021.5, 1370],
           "c_out": [[540, 1236], [540, 1236]], "zoom": [1.0, 1.06], "feather": [18, 18, 18, 18]},
    # 4b in 4:5: same crop, 1276 px wide (0.623 -> 0.660; the photo's room edges fall outside the frame), names
    # bottom held at 4:5 y 1180 (canvas 1465 = 1180 + window 285), plate top 4:5 335 -> 275 (TOP box ends at 264).
    "4b-45": {"file": "K21-4b-plate-45-v05.mkv", "crop": (0, 352, 2048, 2048), "fg_w": 1276, "c_src": [1021.5, 1370],
              "c_out": [[540, 1465], [540, 1465]], "zoom": [1.0, 1.06], "feather": [18, 18, 18, 18]},
}
PLATE_45_CROP_Y0 = 285

_PHOTO_CACHE = {}


def _photo():
    if "im" not in _PHOTO_CACHE:
        _PHOTO_CACHE["im"] = Image.open(PHOTO).convert("RGB")
    return _PHOTO_CACHE["im"]


def _bg(W2, H2, blur, dim):
    key = ("bg", W2, H2, blur, dim)
    if key not in _PHOTO_CACHE:
        full = _photo()
        bgs = max(W2 / full.width, H2 / full.height) * 1.08
        bg = full.resize((round(full.width * bgs), round(full.height * bgs)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
        bg = Image.blend(bg, Image.new("RGB", bg.size, (0, 0, 0)), dim)
        _PHOTO_CACHE[key] = bg.crop(((bg.width - W2) // 2, (bg.height - H2) // 2, (bg.width - W2) // 2 + W2, (bg.height - H2) // 2 + H2))
    return _PHOTO_CACHE[key]


def _ramp(n, f_lo, f_hi):
    """1-D alpha across n photo px: a blurred step at each end (edge inset f, sigma f/2), like a Gaussian-blurred
    inset rectangle, with its own width per edge."""
    from math import erf, sqrt
    d = np.arange(n, dtype=np.float64) + 0.5
    def step(x, f):
        if f <= 0:
            return np.ones_like(x)
        return 0.5 * (1 + np.vectorize(erf)((x - f) / (f / 2 * sqrt(2))))
    return step(d, f_lo) * step(n - d, f_hi)


def _sharp(crop, fg_w, feather):
    key = ("fg", crop, fg_w, tuple(feather))
    if key not in _PHOTO_CACHE:
        full = _photo()
        art = full.crop(crop) if crop else full
        k = art.width / fg_w                             # photo px per output px at z = 1
        fl, ft, fr_, fb = (v * k for v in feather)
        a = np.outer(_ramp(art.height, ft, fb), _ramp(art.width, fl, fr_))
        rgba = art.convert("RGBA")
        rgba.putalpha(Image.fromarray(np.clip(a * 255 + 0.5, 0, 255).astype(np.uint8)))
        _PHOTO_CACHE[key] = rgba
    return _PHOTO_CACHE[key]


def plate(W, H, fg_w, c_src, c_out, z=1.0, blur=34, dim=0.40, feather=36, ss=1, crop=None, bg_shift=(0.0, 0.0)):
    """the real photo (optionally cropped, photo px) sharp at width fg_w*z, its point c_src (cropped px) on output
    c_out (zoom about c_out), over a blurred, dimmed cover-fit enlargement of the whole photo (zoomed about the same
    point, moved by bg_shift output px). The sharp layer is placed with a sub-pixel affine (no integer rounding
    steps). ss = supersample factor. feather: one value or (left, top, right, bottom), output px at z = 1."""
    if isinstance(feather, (int, float)):
        feather = [feather] * 4
    rgba = _sharp(tuple(crop) if crop else None, fg_w, feather)
    W2, H2 = W * ss, H * ss
    bg = _bg(W2, H2, blur * ss, dim)
    ax, ay = c_out[0] * ss, c_out[1] * ss
    bx, by = ax - bg_shift[0] * ss, ay - bg_shift[1] * ss          # the bg point that lands on c_out
    fr = bg.transform((W2, H2), Image.AFFINE, (1 / z, 0, bx - ax / z, 0, 1 / z, by - ay / z), resample=Image.BICUBIC).convert("RGBA")
    s = fg_w * ss * z / rgba.width                      # 2x-canvas px per photo px
    lay = rgba.transform((W2, H2), Image.AFFINE, (1 / s, 0, c_src[0] - ax / s, 0, 1 / s, c_src[1] - ay / s), resample=Image.BICUBIC)
    fr.alpha_composite(lay)
    return fr


def render_photo_clip(sid, n, out):
    """PHOTO_SHOTS[sid] as an n-frame 1080x1920 ffv1 clip: per frame, rendered at 2x and LANCZOS-downscaled once."""
    L = PHOTO_SHOTS[sid]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{K.W}x{K.H}", "-r", str(K.FPS),
                          "-i", "-", "-c:v", "ffv1", "-pix_fmt", "rgb24", str(out)], stdin=subprocess.PIPE)
    (c0, c1), (z0, z1) = L["c_out"], L["zoom"]
    for i in range(n):
        u = i / max(1, n - 1)                            # linear: constant speed, moving on the first and last frame
        co = [K.lerp(c0[0], c1[0], u), K.lerp(c0[1], c1[1], u)]
        fr = plate(K.W, K.H, L["fg_w"], L["c_src"], co, K.lerp(z0, z1, u), 34, 0.40, L["feather"], ss=2, crop=L["crop"],
                   bg_shift=(co[0] - c0[0], co[1] - c0[1]))
        p.stdin.write(fr.resize((K.W, K.H), Image.LANCZOS).convert("RGB").tobytes())
    p.stdin.close()
    if p.wait() != 0:
        sys.exit("encode failed: " + str(out))
    print(out.name, n, "frames")


def photo_geometry(sid_or_ec, z, c_out=None):
    """where the crop's landmarks land on screen at zoom z (output px): plate rect, names box, note top."""
    if isinstance(sid_or_ec, str):
        L = PHOTO_SHOTS[sid_or_ec]
        crop, fg_w, c_src = L["crop"], L["fg_w"], L["c_src"]
        c_out = c_out or L["c_out"][0]
    else:
        e = sid_or_ec
        crop, fg_w, c_src, c_out = (0, 0, 2048, 2048), e["fg_w"], e["panel_c_src"], e["panel_c_out"]
    s = fg_w * z / (crop[2] - crop[0])
    to = lambda x, y: (c_out[0] + (x - crop[0] - c_src[0]) * s, c_out[1] + (y - crop[1] - c_src[1]) * s)
    return {"scale_out_per_photo_px": round(s, 4), "plate": [round(v, 1) for v in (*to(crop[0], crop[1]), *to(crop[2], crop[3]))],
            "names_box": [round(v, 1) for v in (*to(815, 1663), *to(1228, 1722))], "names_w_px": round(413 * s, 1),
            "note_top_y": round(to(760, 418)[1], 1), "dome_top_y": round(to(1022, 44)[1], 1)}


R = type("R", (), {})()          # namespace reframe_45.endcard45 expects (R.EC, R.endcard_file)
R.EC = EC


def endcard_file():
    key = hashlib.sha256((K.sha256(PHOTO) + K.sha256(ROOT / EC["logo"]) + json.dumps(R.EC, sort_keys=True) + "rose-v3").encode()).hexdigest()[:10]
    return PREP / f"endcard_ROSE-K21_{key}_1080x1920_24fps.mkv"


R.endcard_file = endcard_file


def build_endcard(_render_rel=None):
    """end card 32.00-35.00: real photo plate (whole photo), push-in 1.00 -> 1.06 about the names (held in place),
    "Personalize yours" + store lockup (logo pill) fixed in the band above the plate (round standard)."""
    out = R.endcard_file()
    if out.exists():
        return out
    PREP.mkdir(parents=True, exist_ok=True)
    W, H, FPS = K.W, K.H, K.FPS
    e = R.EC
    txt, _ = K.text_block([e["text"]], e["text_size"], e["text_center_y"])
    logo = Image.open(ROOT / e["logo"]).convert("RGBA")
    lh = round(logo.height * e["logo_w"] / logo.width)
    logo = logo.resize((e["logo_w"], lh), Image.LANCZOS)
    pill = e["logo_pill"]
    lock = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lx, ly = (W - e["logo_w"]) // 2, round(e["logo_center_y"] - lh / 2)
    ImageDraw.Draw(lock).rounded_rectangle((lx - pill["pad_x"], ly - pill["pad_y"], lx + e["logo_w"] + pill["pad_x"], ly + lh + pill["pad_y"]),
                                           pill["radius"], fill=tuple(pill["rgba"]))
    lock.alpha_composite(logo, (lx, ly))
    n = K.fr(e["dur_s"])
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "ffv1", "-pix_fmt", "rgb24", str(out)], stdin=subprocess.PIPE)
    for i in range(n):
        z = K.lerp(*e["zoom"], i / max(1, n - 1))      # linear: constant speed to the last frame
        fr = plate(W, H, e["fg_w"], e["panel_c_src"], e["panel_c_out"], z, e["bg_blur"], e["bg_dim"], e["fg_feather"], ss=EC_SS)
        fr = fr.resize((W, H), Image.LANCZOS)
        fr.alpha_composite(lock)
        fr.alpha_composite(txt)
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    print("end card:", out.name, n, "frames")
    return out


K.build_endcard = build_endcard

# ---------------------------------------------------------------- captions: zones by detection, dome protected
_cz = importlib.util.spec_from_file_location("caption_zones", M003 / "caption_zones.py")
CZ = importlib.util.module_from_spec(_cz); _cz.loader.exec_module(CZ)
CZ.panels = lambda rgb, concept, min_inliers=14: []      # MJ4U-003 suncatcher matcher: not this product
_orig_protect = CZ.protect_rects


def protect_rects(seg, li):
    """caption_protect (static, source px) + caption_protect_keys [{t, rect}] (segment-local seconds, linear),
    both moved with the segment's edit move into output px."""
    out = _orig_protect(seg, li)
    keys = seg.spec.get("caption_protect_keys")
    if keys:
        t = li / K.FPS
        rect = [K.interp_keys([{"t": k["t"], "v": k["rect"][j]} for k in keys], t, "v") for j in range(4)]
        s, sx0, sy0 = seg.transform(li)
        x0, y0, x1, y1 = rect
        out = out + [((x0 - sx0) * s, (y0 - sy0) * s, (x1 - sx0) * s, (y1 - sy0) * s)]
    return out


CZ.protect_rects = protect_rects
_orig_assign = CZ.assign


def assign_forced_centres(K_, recipe_path, debug_dir=None):
    """v04: a card may carry "force_center_y" (9:16 px) when neither TOP nor LOWER is clear of faces and the lamp's
    lettering on every frame under it (HB: her face fills the top strip, the lamp the lower third). The kit's
    detector is re-run at that centre and its numbers are written to the sidecar row with the reason; the card keeps
    that one centre for its whole time on screen."""
    res = _orig_assign(K_, recipe_path, debug_dir)
    os.environ["CZ_DISABLE"] = "1"
    try:
        r = K_.load_recipe(recipe_path)
    finally:
        os.environ.pop("CZ_DISABLE", None)
    for aid, a in r["_arms"].items():
        for c in a["caps"]:
            fy = c.get("force_center_y")
            if fy is None:
                continue
            needs = set()
            for n in CZ.sample_frames(c):
                e = next(e for e in a["tl"] if e["f0"] <= n < e["f1"])
                needs.add((e["seg"], n - e["f0"]))
            frames = CZ.render_samples(K_, r, needs)
            bb = CZ.zone_bbox(K_, c, fy)
            fo = po = em = 0
            hits = set()
            for n in CZ.sample_frames(c):
                e = next(e for e in a["tl"] if e["f0"] <= n < e["f1"])
                rgb, prot = frames[(e["seg"], n - e["f0"])]
                for f in CZ.faces(rgb):
                    ov = CZ.inter(f["box"], bb)
                    if ov > 0:
                        fo += ov; hits.add(round(n / K_.FPS, 2))
                    em += CZ.touches_eyes_mouth(f, bb)
                for pr in prot:
                    ov = CZ.inter(pr, bb)
                    if ov > 0:
                        po += ov; hits.add(round(n / K_.FPS, 2))
            for row in res["arms"][aid]:
                if tuple(row["lines"]) == tuple(c["lines"]) and row["start_s"] == c["start_s"]:
                    row.update(zone=f"CENTRE{fy}", zone_center_y=fy, bbox=[round(v) for v in bb],
                               status=f"FORCED centre y {fy}: {c.get('force_reason', '')} | detector at this centre: face {round(fo)} px2"
                                      f" (eye/mouth hits {em}), protect {round(po)} px2, times {sorted(hits)[:12]}")
                    print(f"  {r['concept']} {aid} {c['start_s']:5.2f} {row['status'][:220]}")
    CZ.sidecar(recipe_path).write_text(json.dumps(res, indent=1))
    return res


CZ.assign = assign_forced_centres
CZ.install(K)

_mb = importlib.util.spec_from_file_location("music_bed", M003 / "music_bed.py")
MB = importlib.util.module_from_spec(_mb); _mb.loader.exec_module(MB); MB.install(K, RECIPE, PREP)


# ---------------------------------------------------------------- prepared stills
def card_text_png(out):
    """hook A's vase card: "Sophia, / Happy Valentine's, / W." in a handwriting face, dark ink, sized to the
    generated blank card (CLIP-HA-r2: card x 218-406, y 752-863 source px; the holder clip sits bottom centre)."""
    fnt_path = "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf"
    W_, H_ = 180 * 4, 104 * 4                      # drawn at 4x, the overlay scales it to the card
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ink = (52, 30, 40, 235)
    f1 = ImageFont.truetype(fnt_path, 26 * 4)
    d.text((10 * 4, 0), "Sophia,", font=f1, fill=ink)
    d.text((22 * 4, 24 * 4), "Happy", font=f1, fill=ink)
    d.text((14 * 4, 48 * 4), "Valentine's,", font=f1, fill=ink)
    d.text((W_ - 12 * 4, 72 * 4), "W.", font=f1, fill=ink, anchor="ra")   # right of the holder clip
    if d.textbbox((14 * 4, 48 * 4), "Valentine's,", font=f1)[2] > W_ - 8:
        raise SystemExit("card text wider than the card")
    im = im.filter(ImageFilter.GaussianBlur(1.2))
    # keep the full sprite box (the kit crops to the alpha bbox; a corner dot pins the box size)
    ImageDraw.Draw(im).point([(0, 0), (W_ - 1, H_ - 1)], fill=(0, 0, 0, 1))
    im.save(out)


def prep():
    """HA card text + the v03 real-photo clips (4a, 4b, 4b in 4:5), each exactly as long as its slot in the body."""
    PREP.mkdir(parents=True, exist_ok=True)
    card_text_png(PREP / "HA-card-text.png")
    r = K.load_recipe(RECIPE)
    tl = next(iter(r["_arms"].values()))["tl"]
    n = {e["seg"]: e["f1"] - e["f0"] for e in tl}
    for sid, L in PHOTO_SHOTS.items():
        render_photo_clip(sid, n[sid.split("-")[0]], PREP / L["file"])
        print(" ", sid, "z start", json.dumps(photo_geometry(sid, L["zoom"][0])), "\n  ", sid, "z end", json.dumps(photo_geometry(sid, L["zoom"][1], L["c_out"][1])))
    for tag, e in (("end card 9:16", EC), ("end card 4:5", dict(EC, **EC45))):
        print(" ", tag, "z start", json.dumps(photo_geometry(e, e["zoom"][0])), "\n  ", tag, "z end", json.dumps(photo_geometry(e, e["zoom"][1])))


# ---------------------------------------------------------------- checks beyond the kit
def joins(r, a):
    """frames where a segment flagged "continuous_with" hands over to that segment (same clip, contiguous source
    time): a split for timeline bookkeeping, not a cut (v05: arm A's shot-2 head "2h" -> "2")."""
    out = set()
    for x, y in zip(a["tl"], a["tl"][1:]):
        if r["segments"][x["seg"]].get("continuous_with") == y["seg"]:
            out.add(y["f0"])
    return out


def planned_cuts(r, a):
    return sorted({e["f0"] for e in a["tl"]} - {0} - joins(r, a))


def dup_frames(path, segs):
    """consecutive identical decoded frames inside each moving clip segment (the BOTSD clips are 24 fps motion in a
    60 fps container: a bad sampling phase would show as repeats)."""
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:v", "-f", "framemd5", "-"], capture_output=True, text=True).stdout
    md = [ln.split(",")[-1].strip() for ln in out.splitlines() if ln and not ln.startswith("#")]
    res = {}
    for sid, f0, f1 in segs:
        res[sid] = sum(1 for i in range(f0 + 1, f1) if md[i] == md[i - 1])
    return res


def cut_scores(path, planned):
    """scdet score (threshold 0) on every frame: the score at each planned cut vs the highest score anywhere else.
    A same-subject cut (v02's 4b1 -> 4b2, two framings of one photo) can sit under the kit's 12 threshold and still
    be a clean hard cut: it must stand far above every non-cut frame."""
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vf", "scdet=threshold=0,metadata=print:key=lavfi.scd.score",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    sc = [float(x) for x in re.findall(r"lavfi.scd.score=([\d.]+)", err)]
    at = {c: round(max(sc[max(0, c - 1):c + 2]), 3) for c in planned}
    near = {i for c in planned for i in range(c - 1, c + 2)}
    other = max(v for i, v in enumerate(sc) if i not in near)
    return {"at_planned_cuts": at, "max_elsewhere": round(other, 3), "min_cut_over_max_elsewhere": round(min(at.values()) / max(other, 1e-6), 2)}


def check2():
    K.check(RECIPE)
    r = K.load_recipe(RECIPE)
    sc = json.loads((HERE / "rough-selfcheck.json").read_text())
    rules = {}
    for k, a in r["_arms"].items():
        cards = sorted(a["caps"], key=lambda c: c["f0"])
        merged = []      # a card split at a cut (same text, gap 0) counts as one card on screen
        for c in cards:
            if merged and merged[-1]["lines"] == c["lines"] and merged[-1]["f1"] == c["f0"]:
                merged[-1] = dict(merged[-1], f1=c["f1"], end_s=c["end_s"], split=True)
            else:
                merged.append(dict(c))
        rows = []
        for i, c in enumerate(merged):
            words = len(" ".join(c["lines"]).split())
            chars = len(" ".join(c["lines"]))
            on = (c["f1"] - c["f0"]) / K.FPS
            need = max(1.5, 0.5 + 0.33 * words)
            gap = None if i == 0 else round((c["f0"] - merged[i - 1]["f1"]) / K.FPS, 3)
            rows.append({"text": " / ".join(c["lines"]), "on_s": round(c["f0"] / K.FPS, 3), "off_s": round(c["f1"] / K.FPS, 3),
                         "dur_s": round(on, 3), "words": words, "w_per_s": round(words / on, 2), "cps": round(chars / on, 1),
                         "min_on_s": round(need, 2), "lines": len(c["lines"]), "max_line_chars": max(len(x) for x in c["lines"]),
                         "split_at_cut": bool(c.get("split")), "gap_before_s": gap,
                         "ok": words / on <= 2.5 + 1e-6 and chars / on <= 17 and on >= need - 0.5 / K.FPS and len(c["lines"]) <= 2
                         and max(len(x) for x in c["lines"]) <= 30 and words <= 8 and (gap is None or gap < 1e-6 or gap >= 0.5 - 1e-6)})
        rules[k] = rows
    sc["readme_2a_captions"] = rules
    sc["dup_frames_in_clip_segments"] = {}
    sc["names_on_screen_frames"] = {}
    for k, a in r["_arms"].items():
        segs = [(e["seg"], e["f0"], e["f1"]) for e in a["tl"] if r["segments"][e["seg"]]["type"] == "clip"]
        sc["dup_frames_in_clip_segments"][k] = dup_frames(K.out_name(r, a), segs)
        pc = planned_cuts(r, a)
        m = sc["arms"][k]
        m["planned_cuts"] = pc
        m["joins_not_cuts"] = sorted(joins(r, a))
        m["cuts_missing"] = [c for c in pc if not any(abs(c - d) <= 1 for d in m["scene_cuts_frames"])]
        m["cuts_extra"] = [d for d in m["scene_cuts_frames"] if not any(abs(c - d) <= 1 for c in pc)]
        sc.setdefault("cut_scores", {})[k] = cut_scores(K.out_name(r, a), pc)
        sc["names_on_screen_frames"][k] = {e["seg"]: e["f1"] - e["f0"] for e in a["tl"] if e["seg"] in ("4b", "6")}
    (HERE / "selfcheck-916.json").write_text(json.dumps(sc, indent=1))
    (HERE / "rough-selfcheck.json").unlink()
    print(json.dumps({k: sc[k] for k in ("dup_frames_in_clip_segments", "names_on_screen_frames", "cut_scores")}, indent=1))


def r45(cmd="build"):
    """4:5 (1080x1350) per-shot re-frame through MJ4U-003's reframe_45.py, with this file as the concept wrapper.
    4a and 4b use a fixed window y0 285; 4b swaps to its own 4:5 photo clip (segments_45) so the card band and the
    photo both fit; every other shot keeps the 9:16 recipe and gets the detector's window."""
    sp = importlib.util.spec_from_file_location("reframe_45", M003 / "reframe_45.py")
    RF = importlib.util.module_from_spec(sp); sp.loader.exec_module(RF)
    me = sys.modules[__name__]
    RF.load_wrapper = lambda concept: (me, K, RECIPE, CZ)
    RF.EC45 = EC45
    RF.out_name = lambda K_, r, arm: CUTS / f"{arm['ad_key']}_45_{r['version']}.mp4"
    _apply = RF.apply_moves

    def apply_moves(r):
        r = _apply(r)
        for sid, spec45 in r.get("segments_45", {}).items():     # 4:5-only segment fields (own plate canvases)
            r["segments"][sid].update(spec45)
        return r
    RF.apply_moves = apply_moves
    _ov = RF.overrides

    def overrides(r):
        o = _ov(r)
        for sid in ("4a", "4b"):
            o.setdefault("crop_y0", {})[sid] = PLATE_45_CROP_Y0
        return o
    RF.overrides = overrides
    if cmd == "plan":
        RF.print_plan(RF.plan(K, CZ, RF.apply_moves(K.load_recipe(RECIPE))))
    else:
        RF.build("K21")


def check45():
    """4:5 deliverables: probe, loudness, black/freeze, detected vs planned cuts, frame diff A vs B, duplicate frames."""
    r = K.load_recipe(RECIPE)
    res = {"arms": {}}
    paths = {k: CUTS / f"{a['ad_key']}_45_{r['version']}.mp4" for k, a in r["_arms"].items()}
    for k, a in r["_arms"].items():
        m = K.measure(paths[k])
        m["duration_ok"] = abs(m["video"]["frames"] - K.NFR) <= 1
        planned = planned_cuts(r, a)
        m["planned_cuts"] = planned
        m["cuts_missing"] = [c for c in planned if not any(abs(c - d) <= 1 for d in m["scene_cuts_frames"])]
        m["cuts_extra"] = [d for d in m["scene_cuts_frames"] if not any(abs(c - d) <= 1 for c in planned)]
        segs = [(e["seg"], e["f0"], e["f1"]) for e in a["tl"] if r["segments"][e["seg"]]["type"] == "clip"]
        m["dup_frames_in_clip_segments"] = dup_frames(paths[k], segs)
        m["cut_scores"] = cut_scores(paths[k], planned)
        res["arms"][k] = m
    md = {k: K.frame_md5s(p) for k, p in paths.items()}
    diff = [i for i, (x, y) in enumerate(zip(md["A"], md["B"])) if x != y]
    res["framediff_A_vs_B"] = {"differing_frames": len(diff), "first": diff[0] if diff else None, "last": diff[-1] if diff else None,
                               "last_s": (diff[-1] + 1) / K.FPS if diff else None, "hook_window_s": r.get("hook_window_s")}
    (HERE / "selfcheck-45.json").write_text(json.dumps(res, indent=1))
    for k, m in res["arms"].items():
        print(k, m["video"]["w"], m["video"]["h"], m["video"]["frames"], m["loudness"], m["cuts_missing"], m["cuts_extra"], m["black"], m["freeze"], m["dup_frames_in_clip_segments"], m["cut_scores"])
    print(res["framediff_A_vs_B"])


def contact_sheet():
    K.contact(RECIPE)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "-h"
    if cmd == "prep":
        prep()
    elif cmd == "build":
        K.build(RECIPE)
    elif cmd == "zones":
        CZ.assign(K, RECIPE, os.environ.get("CZ_DEBUG_DIR"))
    elif cmd == "preview":
        d = Path(os.environ.get("ROUGH_PREVIEW_DIR", "/tmp/rough-preview")); d.mkdir(parents=True, exist_ok=True)
        K.build(RECIPE, [sys.argv[2]], [int(x) for x in sys.argv[3:]], preview_dir=d)
        print("preview frames in", d)
    elif cmd == "check":
        check2()
    elif cmd == "contact":
        contact_sheet()
    elif cmd == "check45":
        check45()
    elif cmd == "r45":
        r45(sys.argv[2] if len(sys.argv) > 2 else "build")
    else:
        print(__doc__)
