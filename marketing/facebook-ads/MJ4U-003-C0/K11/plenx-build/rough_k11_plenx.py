#!/usr/bin/env python3
"""MJ4U-003-C0 K11 35 s rough cuts, arms A (H76) and B (H78), 9:16 only (role 06, 2026-12-03).

Same kit and look as K06 (K06/gatec/rough_k06.py -> MJ4U-133 edit-kit/rough.py, which this reuses): caption style
E4 (Arial Bold 76 px, white, outline + shadow), K06's end-card layout on the K11 artwork, the same 35 s placeholder
bed. K11 differences: upper caption band (centre y 380, 285-475); the real-artwork shots H-A1 and H-B2 are
rendered here from CANVAS-916 with the shot list's keyframed moves; every push-in is an edit move (clips are
locked-camera). Optional soft warm glow on the cushion in B3 (see prep()).

  PY=~/.local/share/rea-video/.venv/bin/python3
  $PY marketing/facebook-ads/MJ4U-003-C0/K11/plenx-build/rough_k11_plenx.py prep|build|check|contact|preview A <frames...>
Deterministic: no random input.
"""
import importlib.util, json, math, os, subprocess, sys, hashlib
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
spec = importlib.util.spec_from_file_location("rough_k06", ROOT / "marketing/facebook-ads/MJ4U-003-C0/K06/gatec/rough_k06.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
K = R.K

RECIPE = HERE / os.environ.get("K11_RECIPE", "plenx-recipe-35s.json")
MEDIA = ROOT / "products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K11/gatec"
CLIPS = MEDIA / "plenx-build/clips"
CUTS = MEDIA / "cuts"
PREP = CUTS / "_prep"
ART = ROOT / "products/suncatcher-dog-memorial/ads/MJ4U-003-C0/designs/K11.png"
W, H, FPS = K.W, K.H, K.FPS

# ---------------------------------------------------------------- overrides (paths, names, end card, music)
R.ART, R.PREP, R.CUTS, R.MEDIA = ART, PREP, CUTS, MEDIA
R.EC = dict(R.EC, panel_c_src=[1025, 1043])      # K11 panel frame x 215-1835, y 366-1720 (05 measure)
K.SHARED["out_dir"] = str(CUTS)
K.OUT_DIR, K.KIT_DIR = CUTS, PREP
K.out_name = lambda r, arm: CUTS / f"K11-{arm['id']}-{r['version']}.mp4"
# per-card caption zones (TOP / LOWER, never over a face or the suncatcher), owner 2026-12-03
_cz = importlib.util.spec_from_file_location("caption_zones", ROOT / "marketing/facebook-ads/MJ4U-003-C0/caption_zones.py")
CZ = importlib.util.module_from_spec(_cz); _cz.loader.exec_module(CZ); CZ.install(K)


def endcard_file():
    key = hashlib.sha256((K.sha256(ART) + json.dumps(R.EC, sort_keys=True) + "k11v1").encode()).hexdigest()[:10]
    return PREP / f"endcard_K11_{key}_1080x1920_24fps.mkv"


R.endcard_file = endcard_file


def music_path(dur):
    """same placeholder as K06 35 s: the MJ4U-133 25 s bed looped once (2 s crossfade), cut, 1.5 s fade out."""
    out = PREP / f"music_placeholder_{dur:g}s.wav"
    if not out.exists():
        PREP.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(R.MUSIC), "-i", str(R.MUSIC), "-filter_complex",
                        f"[1]atrim=start=4,asetpts=PTS-STARTPTS[b];[0][b]acrossfade=d=2[m];"
                        f"[m]atrim=0:{dur},afade=t=out:st={dur - 1.5}:d=1.5", "-ar", "48000", "-ac", "2",
                        "-c:a", "pcm_s16le", str(out)], check=True)
    return out


K.music_path = music_path

_mb = importlib.util.spec_from_file_location("music_bed", ROOT / "marketing/facebook-ads/MJ4U-003-C0/music_bed.py")
MB = importlib.util.module_from_spec(_mb); _mb.loader.exec_module(MB); MB.install(K, RECIPE, PREP)   # Lyria score if the recipe names music_src


# ---------------------------------------------------------------- prepared media
def canvas916():
    """CANVAS-916 (shot list): 2048x3641, K11.png pasted unchanged at (0,796); bands = mirrored, blurred (sigma 60)
    copy of the export's own edge rows, pulled 40 % toward its mean cream tone."""
    out = PREP / "K11-canvas-916.png"
    if out.exists():
        return Image.open(out).convert("RGB")
    art = Image.open(ART).convert("RGB")
    mean = tuple(int(x) for x in np.array(art).reshape(-1, 3).mean(0))
    cv = Image.new("RGB", (2048, 3641))
    top = art.crop((0, 0, 2048, 796)).transpose(Image.FLIP_TOP_BOTTOM)
    bot = art.crop((0, 2048 - 797, 2048, 2048)).transpose(Image.FLIP_TOP_BOTTOM)
    cv.paste(top, (0, 0)); cv.paste(bot, (0, 2844))
    cv.paste(art, (0, 796))
    bl = cv.filter(ImageFilter.GaussianBlur(60))
    bl = Image.blend(bl, Image.new("RGB", bl.size, mean), 0.4)
    bl.paste(art, (0, 796))           # export pixels exact
    bl.save(out)
    return bl


def hermite(u, m0, m1):
    return (u ** 3 - 2 * u ** 2 + u) * m0 + (-2 * u ** 3 + 3 * u ** 2) + (u ** 3 - u ** 2) * m1


def render_crops(name, rects):
    """rects: list of (x0, y0, w) canvas crops (9:16); writes an ffv1 clip at 1080x1920."""
    out = PREP / name
    cv = canvas916()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "ffv1", "-pix_fmt", "rgb24", str(out)], stdin=subprocess.PIPE)
    for x0, y0, w in rects:
        s = W / w
        fr = cv.transform((W, H), Image.AFFINE, (1 / s, 0, x0, 0, 1 / s, y0), resample=Image.BICUBIC)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    print("wrote", out.name, len(rects), "frames")


HOOK_S = float(os.environ.get("K11_HOOK_S", "4.0"))   # owner 2026-12-04: 2.4 s hooks switched too quickly; 4.0 s


def ha1_rects(n=None):
    """H-A1: ECU -> whole panel pull-back. Keys (shot list): t0 W800 x725 y1223; t1 W1640 with panel centre
    (1025,1839) at output (540,930); t3 W1720 same anchor. Moving from frame 0, still moving on the last frame."""
    n = n or round(HOOK_S * FPS)
    tail = n / FPS - 1.0                       # phase 2 length (was 2.0 s in the 3.0 s version)
    k0 = (725.0, 1223.0, 800.0)
    def anchored(w):
        s = W / w
        return (1025 - 540 / s, 1839 - 930 / s, w)
    k1, k3 = anchored(1640.0), anchored(1720.0)
    L01, L13 = math.log(k1[2] / k0[2]), math.log(k3[2] / k1[2])
    v1 = L13 * 1.8 / tail                      # log-W speed entering phase 2 (per s)
    out = []
    for i in range(n):
        t = i / FPS
        if t <= 1.0:
            u = hermite(t, 0.0, v1 / L01)
            w = k0[2] * math.exp(L01 * u)
            x0 = K.lerp(k0[0], k1[0], u); y0 = K.lerp(k0[1], k1[1], u)
            out.append((x0, y0, w))
        else:
            v = (t - 1.0) / tail
            h = 0.8 * v * (2 - v) + 0.2 * v
            out.append(anchored(k1[2] * math.exp(L13 * h)))
    return out


def hb2_rects(n=34):
    """H-B2: push-in W1100 (x560, top 1087) -> W980 (x620, top 1142), ease in-out blended with linear so it moves on
    the first and the last frame."""
    out = []
    for i in range(n):
        u = i / (n - 1)
        h = 0.7 * (u * u * (3 - 2 * u)) + 0.3 * u
        out.append((K.lerp(560, 590, h), K.lerp(1087, 1115, h), K.lerp(1100, 1040, h)))   # 1.4 s (owner: hook too fast), ~6 % travel
    return out


GLOW = {"clip": "CLIP-B3-nosigh.mp4", "in_s": 0.4, "n": 135, "center": [600, 1390], "radius": [330, 150],
        "rgb": [255, 196, 140], "alpha": 0.16, "fade": [2.0, 3.6]}


def b3_glow():
    """soft, shapeless warm glow on the cushion in B3 (script beat 3's colour wash was not generated): a wide
    gaussian ellipse, screen-blended at <=16 %, fading in with the clip's own sun onset. Never sharp, never a shape."""
    out = PREP / "CLIP-B3-glow.mkv"
    g = GLOW
    sfps, sw, sh = K.probe_fps(CLIPS / g["clip"])
    idx = [round((g["in_s"] + i / FPS) * sfps) for i in range(g["n"])]
    frames = K.decode_frames(CLIPS / g["clip"], sorted(set(idx)))
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    cx, cy = g["center"][0] * sw / W, g["center"][1] * sh / H
    rx, ry = g["radius"][0] * sw / W, g["radius"][1] * sh / H
    blob = np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))[..., None]
    col = np.array(g["rgb"], np.float32)[None, None, :] / 255
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{sw}x{sh}", "-r", str(FPS),
                          "-i", "-", "-c:v", "ffv1", "-pix_fmt", "rgb24", str(out)], stdin=subprocess.PIPE)
    for i, a in enumerate(idx):
        t = g["in_s"] + i / FPS
        f = min(max((t - g["fade"][0]) / (g["fade"][1] - g["fade"][0]), 0), 1)
        f = f * f * (3 - 2 * f)
        im = np.asarray(frames[a]).astype(np.float32) / 255
        al = blob * g["alpha"] * f
        scr = 1 - (1 - im) * (1 - col)
        o = im * (1 - al) + scr * al
        p.stdin.write((np.clip(o, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    print("wrote", out.name)


def prep():
    PREP.mkdir(parents=True, exist_ok=True)
    canvas916()
    render_crops("K11-HA1-pullback.mkv", ha1_rects())
    render_crops("K11-HB2-pushin.mkv", hb2_rects())
    if os.environ.get("K11_GLOW", "1") == "1":
        b3_glow()
    # name width report (05 measure: "Daisy" x 1005-1180 in the export = 175 px)
    for nm, rc in (("HA1", ha1_rects()), ("HB2", hb2_rects())):
        ws = [175 * W / w for _, _, w in rc]
        tops = [(1586 - y0) * W / w for _, y0, w in rc]
        print(nm, "name px min/max", round(min(ws)), round(max(ws)), "head-top output y min", round(min(tops)))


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
        K.contact(RECIPE)
    else:
        print(__doc__)
