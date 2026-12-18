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
  - real-photo plate (refs/product/P-HERO.png) for the names close-up (4b) and the end card: sharp photo below the
    caption band, over a blurred, dimmed enlargement of itself; this is the only place the real artwork appears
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
PHOTO = ROOT / "products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K21/refs/product/P-HERO.png"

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

# ---------------------------------------------------------------- real-photo plate (4b canvas + end card)
EC = {"text": "Personalize yours", "text_size": 76, "text_center_y": 322,
      "logo": "library/brand/logo/lockup-horizontal.png", "logo_w": 560, "logo_center_y": 438,
      "logo_pill": {"pad_x": 28, "pad_y": 16, "rgba": [46, 40, 34, 150], "radius": 22},
      "fg_w": 889, "panel_c_src": [327, 392], "panel_c_out": [540, 1093], "zoom": [1.0, 1.06],
      "bg_blur": 34, "bg_dim": 0.40, "fg_feather": 36, "dur_s": 3.0}
PLATE_4B = {"fg_w": 889, "top_y": 560, "scale": 2}   # canvas built at 2x so the kit's push resamples once
# 4:5: the 1350-tall window is cut at y0 285 of the 9:16 canvas: caption band on top (4:5 y 80-272), plate 4:5 y 290-1215
PLATE_4B_45 = {"fg_w": 772, "top_y": 575, "crop_y0": 285}
EC45 = {"text_center_y": 150, "logo_center_y": 262, "fg_w": 734, "panel_c_out": [540, 770]}   # end card, plate 4:5 y 330-1210


def plate(W, H, fg_w, c_src, c_out, z=1.0, blur=34, dim=0.40, feather=36, ss=1):
    """the real photo sharp at width fg_w*z, its point c_src on output c_out (zoom about c_out), over a blurred,
    dimmed cover-fit enlargement of itself (zoomed about the same point). ss = supersample factor of the canvas."""
    art = Image.open(PHOTO).convert("RGB")
    W2, H2 = W * ss, H * ss
    bgs = max(W2 / art.width, H2 / art.height) * 1.08
    bg = art.resize((round(art.width * bgs), round(art.height * bgs)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur * ss))
    bg = Image.blend(bg, Image.new("RGB", bg.size, (0, 0, 0)), dim)
    bg = bg.crop(((bg.width - W2) // 2, (bg.height - H2) // 2, (bg.width - W2) // 2 + W2, (bg.height - H2) // 2 + H2))
    ax, ay = c_out[0] * ss, c_out[1] * ss
    fr = bg.transform((W2, H2), Image.AFFINE, (1 / z, 0, ax - ax / z, 0, 1 / z, ay - ay / z), resample=Image.BICUBIC).convert("RGBA")
    s = fg_w * ss * z / art.width
    spr = art.resize((round(art.width * s), round(art.height * s)), Image.LANCZOS).convert("RGBA")
    f = round(feather * ss * z)
    m = Image.new("L", spr.size, 0)
    ImageDraw.Draw(m).rectangle((f, f, spr.width - f, spr.height - f), fill=255)
    spr.putalpha(m.filter(ImageFilter.GaussianBlur(f / 2)))
    K._paste(fr, spr, round(ax - c_src[0] * s), round(ay - c_src[1] * s))
    return fr


R = type("R", (), {})()          # namespace reframe_45.endcard45 expects (R.EC, R.endcard_file)
R.EC = EC


def endcard_file():
    key = hashlib.sha256((K.sha256(PHOTO) + K.sha256(ROOT / EC["logo"]) + json.dumps(R.EC, sort_keys=True) + "rose-v1").encode()).hexdigest()[:10]
    return PREP / f"endcard_ROSE-K21_{key}_1080x1920_24fps.mkv"


R.endcard_file = endcard_file


def build_endcard(_render_rel=None):
    """end card 32.00-35.00: real photo plate (same layout as 4b), push-in 1.00 -> 1.06 about the plate centre,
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
        z = K.lerp(*e["zoom"], K.ease(i / max(1, n - 1), "smooth"))
        fr = plate(W, H, e["fg_w"], e["panel_c_src"], e["panel_c_out"], z, e["bg_blur"], e["bg_dim"], e["fg_feather"])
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
    PREP.mkdir(parents=True, exist_ok=True)
    card_text_png(PREP / "HA-card-text.png")
    p = PLATE_4B
    ss = p["scale"]
    art = Image.open(PHOTO)
    h = p["fg_w"] * art.height / art.width
    c_out = [540, p["top_y"] + h / 2]
    plate(1080, 1920, p["fg_w"], [art.width / 2, art.height / 2], c_out, 1.0, ss=ss).convert("RGB").save(PREP / "K21-4b-plate-2x.png")
    print("prep done:", PREP, "plate rect (1x):", [540 - p["fg_w"] / 2, p["top_y"], 540 + p["fg_w"] / 2, p["top_y"] + h])
    q = PLATE_4B_45
    h = q["fg_w"] * art.height / art.width
    plate(1080, 1920, q["fg_w"], [art.width / 2, art.height / 2], [540, q["top_y"] + h / 2], 1.0, ss=ss).convert("RGB").save(PREP / "K21-4b-plate-45-2x.png")
    print("4:5 plate rect (1x, 9:16 canvas):", [540 - q["fg_w"] / 2, q["top_y"], 540 + q["fg_w"] / 2, q["top_y"] + h])


# ---------------------------------------------------------------- checks beyond the kit
def dup_frames(path, segs):
    """consecutive identical decoded frames inside each moving clip segment (the BOTSD clips are 24 fps motion in a
    60 fps container: a bad sampling phase would show as repeats)."""
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:v", "-f", "framemd5", "-"], capture_output=True, text=True).stdout
    md = [ln.split(",")[-1].strip() for ln in out.splitlines() if ln and not ln.startswith("#")]
    res = {}
    for sid, f0, f1 in segs:
        res[sid] = sum(1 for i in range(f0 + 1, f1) if md[i] == md[i - 1])
    return res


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
        sc["names_on_screen_frames"][k] = {e["seg"]: e["f1"] - e["f0"] for e in a["tl"] if e["seg"] in ("4b", "6")}
    (HERE / "selfcheck-916.json").write_text(json.dumps(sc, indent=1))
    (HERE / "rough-selfcheck.json").unlink()
    print(json.dumps({k: sc[k] for k in ("readme_2a_captions", "dup_frames_in_clip_segments", "names_on_screen_frames")}, indent=1))


def r45(cmd="build"):
    """4:5 (1080x1350) per-shot re-frame through MJ4U-003's reframe_45.py, with this file as the concept wrapper.
    4b swaps to its own 4:5 plate canvas (fixed window y0 285, push anchored on the plate top) so the card band and
    the photo both fit; every other shot keeps the 9:16 recipe and gets the detector's window."""
    sp = importlib.util.spec_from_file_location("reframe_45", M003 / "reframe_45.py")
    RF = importlib.util.module_from_spec(sp); sp.loader.exec_module(RF)
    me = sys.modules[__name__]
    RF.load_wrapper = lambda concept: (me, K, RECIPE, CZ)
    RF.EC45 = EC45
    RF.out_name = lambda K_, r, arm: CUTS / f"{arm['ad_key']}_45_{r['version']}.mp4"
    _apply = RF.apply_moves

    def apply_moves(r):
        r = _apply(r)
        sg = r["segments"]["4b"]
        sg["src"] = str((PREP / "K21-4b-plate-45-2x.png").relative_to(ROOT))
        sg["move"] = {"zoom": [1.0, 1.06], "src": [1080, 1150], "out": [540, 575], "ease": "smooth",
                      "note": "4:5 plate canvas; push anchored on the plate's top edge (stays at 4:5 y 290)"}
        sg["caption_protect"] = [[308, 1150, 1852, 3000]]
        return r
    RF.apply_moves = apply_moves
    _ov = RF.overrides

    def overrides(r):
        o = _ov(r)
        o.setdefault("crop_y0", {})["4b"] = PLATE_4B_45["crop_y0"]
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
        planned = sorted({e["f0"] for e in a["tl"]} - {0})
        m["planned_cuts"] = planned
        m["cuts_missing"] = [c for c in planned if not any(abs(c - d) <= 1 for d in m["scene_cuts_frames"])]
        m["cuts_extra"] = [d for d in m["scene_cuts_frames"] if not any(abs(c - d) <= 1 for c in planned)]
        segs = [(e["seg"], e["f0"], e["f1"]) for e in a["tl"] if r["segments"][e["seg"]]["type"] == "clip"]
        m["dup_frames_in_clip_segments"] = dup_frames(paths[k], segs)
        res["arms"][k] = m
    md = {k: K.frame_md5s(p) for k, p in paths.items()}
    diff = [i for i, (x, y) in enumerate(zip(md["A"], md["B"])) if x != y]
    res["framediff_A_vs_B"] = {"differing_frames": len(diff), "first": diff[0] if diff else None, "last": diff[-1] if diff else None,
                               "last_s": (diff[-1] + 1) / K.FPS if diff else None, "hook_window_s": r.get("hook_window_s")}
    (HERE / "selfcheck-45.json").write_text(json.dumps(res, indent=1))
    for k, m in res["arms"].items():
        print(k, m["video"]["w"], m["video"]["h"], m["video"]["frames"], m["loudness"], m["cuts_missing"], m["cuts_extra"], m["black"], m["freeze"], m["dup_frames_in_clip_segments"])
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
