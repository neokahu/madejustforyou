#!/usr/bin/env python3
"""K06-only prep for the rough cut (role 06). Deterministic; builds derived sources that the shared kit
(edit-kit/rough.py, read-only) cannot make, into ROUGH-CUTS/_K06-work/ (gitignored media):

  p1-clean.png        P1-t4 plate with the generated ornament REMOVED (owner ruling 2026-11-26 "no double layer"):
                      the render-registered outline, dilated, filled from the surrounding background (normalised
                      convolution). The generated cord above the tab is kept (it is not ornament design).
  p1-bg-d14.png       p1-clean defocused (beat 2 background), p1-bg-d24.png (beat 4 background), p1-bg-d10.png (hook B ECU)
  v3-clean.mkv        accepted clip K06-V3-v1 with the generated ornament removed on every frame (SIFT similarity
                      track of the real render -> mask -> fill); v3-track.json = per-frame track (render bbox centre/width
                      in clip px), used as the overlay keys in the recipe
  f5-plate.png        K06-F5a-plate-t1 with 480 px of soft wall added on top (faces under the fixed K06 caption band
                      otherwise) and Dad's head defocused (07: <=3 sharp faces)
  f5-hand.png         Sofia's hand (thumb + index) cut from f5-plate, layered over the composited render in 5a/5b
  f5-cord.png         short gold cord sprite (fades upward) above the tab in 5a/5b
  hookB.mkv           arm-B hook (2.0 s) pre-rendered: 3-phase camera (micro drift, snap pull-back, settle) that the
                      kit's single-ease move cannot express; layers = p1-clean + p1-bg-d10 (crossfade) + real render

Run from the repo root:  python3 marketing/facebook-ads/MJ4U-133-C0/K06/edit/k06_prep.py [all|p1|v3|f5|hookb]
"""
import json, math, subprocess, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "marketing/facebook-ads/MJ4U-133-C0/edit-kit"))
import rough  # noqa: E402  (read-only use of the shared kit's Overlay / transforms)

A = "products/MJ4U-133-family-wood-ornament/ads"
WORK = ROOT / A / "MJ4U-133-C0/ROUGH-CUTS/_K06-work"
RENDER = ROOT / A / "renders/MJ4U-133-K06-render.png"
P1 = ROOT / A / "MJ4U-133-C0/K06/first-frames/K06-P1-t4.png"
F5A = ROOT / A / "MJ4U-133-C0/K06/first-frames/K06-F5a-plate-t1.png"
V3 = ROOT / A / "MJ4U-133-C0/REVIEW-accepted-shots/K06/01_K06-V3-v1.mp4"

# P1-t4 registration of the real render (SIFT-free brute search, |diff| on the render alpha, 2 px grid):
# render alpha bbox (2666 px wide) centre at plate (780, 1666), width 1222 plate px (true 5 in scale per 07).
P1_REG = {"cx": 780, "cy": 1666, "w": 1222}
F5_TOP = 480          # px of soft wall added above the F5a plate
BBOX = (270, 194, 2936, 2926)   # render alpha bbox


def render_rgba():
    r = Image.open(RENDER).convert("RGBA")
    return r.crop(r.getchannel("A").getbbox())


def placed_mask(size, cx, cy, w, dilate):
    """render alpha placed with its bbox centre at (cx, cy), bbox width w, dilated -> uint8 mask"""
    r = render_rgba()
    h = w * r.height / r.width
    a = r.getchannel("A").resize((max(1, round(w)), max(1, round(h))), Image.BILINEAR)
    m = Image.new("L", size, 0)
    m.paste(a, (round(cx - w / 2), round(cy - h / 2)))
    m = np.asarray(m) > 20
    if dilate:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * dilate + 1, 2 * dilate + 1))
        m = cv2.dilate(m.astype(np.uint8), k) > 0
    return m


def fill(img, mask):
    """fill masked pixels from the surroundings: multi-scale normalised convolution (small scales win)."""
    im = img.astype(np.float32)
    keep = (~mask).astype(np.float32)
    out = im.copy()
    todo = mask.copy()
    for sig in (6, 12, 24, 48, 96, 192):
        k = int(sig * 3) * 2 + 1
        num = cv2.GaussianBlur(im * keep[..., None], (k, k), sig)
        den = cv2.GaussianBlur(keep, (k, k), sig)
        ok = todo & (den > 0.08)
        out[ok] = num[ok] / den[ok][:, None]
        todo &= ~ok
        if not todo.any():
            break
    # soften the seam: feather the filled area 3 px into the original
    mm = cv2.GaussianBlur(mask.astype(np.float32), (7, 7), 2)[..., None]
    return np.clip(im * (1 - mm) + out * mm, 0, 255).astype(np.uint8)


def defocus(img, sigma):
    k = int(sigma * 3) * 2 + 1
    return cv2.GaussianBlur(img, (k, k), sigma)


# ------------------------------------------------------------------ P1
def build_p1():
    WORK.mkdir(parents=True, exist_ok=True)
    im = np.asarray(Image.open(P1).convert("RGB"))
    m = placed_mask((im.shape[1], im.shape[0]), dilate=14, **P1_REG)
    clean = fill(im, m)
    Image.fromarray(clean).save(WORK / "p1-clean.png")
    for s in (10, 14, 24):
        Image.fromarray(defocus(clean, s)).save(WORK / f"p1-bg-d{s}.png")
    print("p1 done")


# ------------------------------------------------------------------ V3
def build_v3():
    WORK.mkdir(parents=True, exist_ok=True)
    r = cv2.imread(str(RENDER), cv2.IMREAD_UNCHANGED)[BBOX[1]:BBOX[3], BBOX[0]:BBOX[2]]
    RS = 0.4
    rs = cv2.resize(r, None, fx=RS, fy=RS, interpolation=cv2.INTER_AREA)
    sift = cv2.SIFT_create(6000)
    kr, dr = sift.detectAndCompute(cv2.cvtColor(rs[..., :3], cv2.COLOR_BGR2GRAY), (rs[..., 3] > 200).astype(np.uint8) * 255)
    cap = cv2.VideoCapture(str(V3))
    frames = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        frames.append(f)
    bf = cv2.BFMatcher()
    raw = []
    for f in frames:
        kf, df = sift.detectAndCompute(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), None)
        good = [x for x, y in bf.knnMatch(dr, df, k=2) if x.distance < 0.75 * y.distance]
        src = np.float32([kr[x.queryIdx].pt for x in good]); dst = np.float32([kf[x.trainIdx].pt for x in good])
        cv2.setRNGSeed(7)
        M, _ = cv2.estimateAffinePartial2D(src, dst, ransacReprojThreshold=2.0, maxIters=5000, confidence=0.999)
        s = float(np.hypot(M[0, 0], M[1, 0]))
        c = M @ np.array([1333 * RS, 1366 * RS, 1.0])
        raw.append([s * 2666 * RS, float(c[0]), float(c[1])])
    raw = np.array(raw)
    # smooth the track (the camera move is smooth): cubic fit of log-width and centre vs frame
    n = np.arange(len(raw))
    track = np.stack([np.exp(np.polyval(np.polyfit(n, np.log(raw[:, 0]), 4), n)),
                      np.polyval(np.polyfit(n, raw[:, 1], 3), n),
                      np.polyval(np.polyfit(n, raw[:, 2], 4), n)], 1)
    resid = np.abs(track - raw).max(0)
    json.dump({"fps": 24, "frames": [{"n": int(i), "w": round(float(t[0]), 2), "cx": round(float(t[1]), 2), "cy": round(float(t[2]), 2)}
                                     for i, t in enumerate(track)], "fit_max_residual_px": [round(float(x), 2) for x in resid]},
              open(WORK / "v3-track.json", "w"), indent=1)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "720x1280", "-r", "24", "-i", "-",
                          "-c:v", "ffv1", "-pix_fmt", "bgr0", str(WORK / "v3-clean.mkv")], stdin=subprocess.PIPE)
    for f, t in zip(frames, track):
        m = placed_mask((f.shape[1], f.shape[0]), t[1], t[2], t[0], dilate=max(8, round(t[0] * 0.012)))
        p.stdin.write(fill(f, m).tobytes())
    p.stdin.close(); p.wait()
    print("v3 done; fit residual px", resid)


# ------------------------------------------------------------------ F5a plate (5a / 5b)
def build_f5():
    WORK.mkdir(parents=True, exist_ok=True)
    im = Image.open(F5A).convert("RGB")
    w, h = im.size
    # soft wall above: stretch the top 120 rows (plain warm wall/ceiling) up 480 px, blurred
    top = im.crop((0, 0, w, 120)).resize((w, F5_TOP + 120), Image.BICUBIC).filter(ImageFilter.GaussianBlur(18))
    ext = Image.new("RGB", (w, h + F5_TOP))
    ext.paste(top, (0, 0))
    m = Image.new("L", (w, F5_TOP + 120), 0)
    ImageDraw.Draw(m).rectangle((0, 0, w, F5_TOP + 30), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(30))
    ext.paste(im, (0, F5_TOP))
    ext.paste(top, (0, 0), m)
    # Dad soft (07: <=3 sharp faces): feathered ellipse over his head, plate px (430, 520) +480
    arr = np.asarray(ext).astype(np.float32)
    bl = cv2.GaussianBlur(arr, (0, 0), 7)
    mk = Image.new("L", ext.size, 0)
    ImageDraw.Draw(mk).ellipse((250, 260 + F5_TOP, 610, 790 + F5_TOP), fill=255)
    mk = np.asarray(mk.filter(ImageFilter.GaussianBlur(40))).astype(np.float32)[..., None] / 255
    ext = Image.fromarray((arr * (1 - mk) + bl * mk).astype(np.uint8))
    ext.save(WORK / "f5-plate.png")
    # Sofia's hand (thumb + index + back of hand) over the composited ornament: skin mask in the hand box
    a = np.asarray(ext).astype(np.int32)
    x0, y0, x1, y1 = 880, 1265 + F5_TOP, 1125, 1470 + F5_TOP
    sub = a[y0:y1, x0:x1]
    R, G, B = sub[..., 0], sub[..., 1], sub[..., 2]
    hsv = cv2.cvtColor(sub.astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.int32)
    skin = (R > 120) & (R - B > 45) & (R - G > 18) & (hsv[..., 1] > 55)
    sk = skin.astype(np.uint8)
    sk = cv2.morphologyEx(sk, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    sk = cv2.morphologyEx(sk, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    nlab, lab, st, _ = cv2.connectedComponentsWithStats(sk)
    big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    sk = (lab == big).astype(np.uint8) * 255
    sk = cv2.GaussianBlur(sk, (5, 5), 1.2)
    hand = Image.new("RGBA", ext.size, (0, 0, 0, 0))
    crop = ext.crop((x0, y0, x1, y1)).convert("RGBA")
    crop.putalpha(Image.fromarray(sk))
    hand.paste(crop, (x0, y0))
    hand.save(WORK / "f5-hand.png")
    # cord sprite: 3 px gold line, 120 px tall, alpha fading upward
    cord = Image.new("RGBA", (6, 120), (0, 0, 0, 0))
    for y in range(120):
        ImageDraw.Draw(cord).line([(3, y), (3, y)], fill=(201, 163, 82, int(230 * (y / 119) ** 1.5)), width=3)
    cord.save(WORK / "f5-cord.png")
    print("f5 done; hand bbox", hand.getchannel("A").getbbox())


# ------------------------------------------------------------------ hook B pre-render
HOOKB = {
    # render-scale camera keys: t (s), s_r (render px -> screen px), render point (rx, ry) placed at screen point (X, Y)
    # 05 shotlist §2 B-1, with the end at the P1 cover limit (s_r 0.322 = plate zoom 1.0; the planned 0.284 would letterbox)
    "keys": [
        {"t": 0.0, "s": 1.18, "r": [2530, 1350], "o": [540, 970]},
        {"t": 0.2, "s": 1.15, "r": [2530, 1350], "o": [540, 970]},
        {"t": 1.0, "s": 0.3223, "r": [1603, 1560], "o": [540, 1157]},
        {"t": 2.0, "s": 0.3352, "r": [1603, 1560], "o": [540, 1157]},
    ],
    "eases": ["linear", "inout_cubic_log", "linear"],
    "defocus_overlay": {"img": "p1-bg-d10.png", "opacity_keys": [[0.0, 1.0], [0.45, 1.0], [0.85, 0.0]]},
    "shadow": {"dx": 6, "dy": 8, "blur": 8, "opacity": 0.35},
}


def build_hookb():
    k = P1_REG["w"] / 2666.0        # render px -> plate px
    cover = max(rough.W / 1536, rough.H / 2752)

    def plate_pt(rx, ry):
        return P1_REG["cx"] + (rx - 1603) * k, P1_REG["cy"] + (ry - 1560) * k

    class HookB(rough.Segment):
        def transform(self, i):
            t = i / rough.FPS
            ks = HOOKB["keys"]
            j = max(q for q in range(len(ks) - 1) if ks[q]["t"] <= t + 1e-9) if t < ks[-1]["t"] else len(ks) - 2
            a, b = ks[j], ks[j + 1]
            u = min(1.0, max(0.0, (t - a["t"]) / (b["t"] - a["t"])))
            e = HOOKB["eases"][j]
            if e == "inout_cubic_log":
                u = 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2
                sr = math.exp(rough.lerp(math.log(a["s"]), math.log(b["s"]), u))
            else:
                sr = rough.lerp(a["s"], b["s"], u)
            px, py = plate_pt(rough.lerp(a["r"][0], b["r"][0], u), rough.lerp(a["r"][1], b["r"][1], u))
            qx, qy = rough.lerp(a["o"][0], b["o"][0], u), rough.lerp(a["o"][1], b["o"][1], u)
            s = sr / k
            s = max(s, cover)
            sx0, sy0 = px - qx / s, py - qy / s
            sx0 = min(max(sx0, 0.0), 1536 - rough.W / s)
            sy0 = min(max(sy0, 0.0), 2752 - rough.H / s)
            return s, sx0, sy0

    work_rel = str((WORK).relative_to(ROOT))
    ok = HOOKB["defocus_overlay"]["opacity_keys"]
    spec = {"type": "still", "src": f"{work_rel}/p1-clean.png", "overlays": [
        {"image": f"{work_rel}/{HOOKB['defocus_overlay']['img']}",
         "keys": [{"t": 0, "cx": 768, "cy": 1376, "w": 1536}] + [{"t": t, "opacity": o} for t, o in ok]},
        {"image": str(RENDER.relative_to(ROOT)), "keys": [{"t": 0, "cx": P1_REG["cx"], "cy": P1_REG["cy"], "w": P1_REG["w"]}],
         "shadow": HOOKB["shadow"]}]}
    seg = HookB("B1B", spec, 48)
    seg.load()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{rough.W}x{rough.H}", "-r", "24",
                          "-i", "-", "-c:v", "ffv1", "-pix_fmt", "rgb24", str(WORK / "hookB.mkv")], stdin=subprocess.PIPE)
    for i in range(48):
        p.stdin.write(seg.render(i).convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    json.dump(HOOKB, open(WORK / "hookB-params.json", "w"), indent=1)
    print("hookB done")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    for name, fn in (("p1", build_p1), ("v3", build_v3), ("f5", build_f5), ("hookb", build_hookb)):
        if what in ("all", name):
            fn()
