#!/usr/bin/env python3
"""K21 arms A and B, 35 s rough cuts (role 06), 9:16, built on the PlenxAI clips/stills (2026-12-03).
Same kit and house style as K06 (K06/plenx-build/rough_k06_plenx.py -> K06/gatec/rough_k06.py -> MJ4U-133-C0/edit-kit/rough.py):
Arial Bold captions, white + 10 px black outline + soft shadow, no box; end card = moving plate of the real artwork
designs/K21.png + "Personalize yours" + logo pill (K06 layout); music = the round's placeholder bed looped to 35 s.
Only the concept paths, the name close-up canvas and the 1.5 s contact sheet are new here.

  PY=~/.local/share/rea-video/.venv/bin/python3
  $PY marketing/facebook-ads/MJ4U-003-C0/K21/plenx-build/rough_k21_plenx.py prep|build|check|contact|preview A <frames...>
Deterministic: no random input.
"""
import hashlib, importlib.util, json, os, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

CONCEPT = "K21"
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("rough_k06", HERE.parents[1] / "K06/gatec/rough_k06.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
K = R.K
ROOT = R.ROOT
RECIPE = HERE / os.environ.get("PLENX_RECIPE", "plenx-recipe-35s.json")

# ---- concept paths (the K06 module's end-card code reads these module globals)
R.MEDIA = ROOT / f"products/suncatcher-dog-memorial/ads/MJ4U-003-C0/{CONCEPT}/gatec"
R.CUTS = R.MEDIA / "cuts"
R.PREP = R.CUTS / "_prep"
R.ART = ROOT / f"products/suncatcher-dog-memorial/ads/MJ4U-003-C0/designs/{CONCEPT}.png"
K.OUT_DIR = R.CUTS
K.KIT_DIR = R.PREP
K.SHARED["out_dir"] = str(R.CUTS)
K.out_name = lambda r, arm: R.CUTS / f"{CONCEPT}-{arm['id']}-{r['version']}.mp4"
# per-card caption zones (TOP / LOWER, never over a face or the suncatcher), owner 2026-12-03
_cz = importlib.util.spec_from_file_location("caption_zones", ROOT / "marketing/facebook-ads/MJ4U-003-C0/caption_zones.py")
CZ = importlib.util.module_from_spec(_cz); _cz.loader.exec_module(CZ); CZ.install(K)


def install_dissolve():
    """camera-plan.md: one 0.4 s cross dissolve S4 -> S5a (into the memory, time jump); helper copied from
    rough_k09_plenx.py. A segment spec with "dissolve_from": {"seg": "S4", "frames": 10} blends its first N frames over
    the named segment's continuation (that segment played N frames past its timeline end; a still has unlimited handle)."""
    r = json.loads(RECIPE.read_text())
    lens = {e["seg"]: round((e["end_s"] - e["start_s"]) * K.FPS) for e in r["body_timeline"]}
    orig = K.Segment.render
    helpers = {}

    def render(self, i):
        im = orig(self, i)
        d = self.spec.get("dissolve_from")
        if not d or i >= d["frames"]:
            if d and i == d["frames"]:
                helpers.pop(self.id, None)
            return im
        if self.id not in helpers:
            spec = dict(r["segments"][d["seg"]])
            spec.pop("out_s", None)
            h = K.Segment(d["seg"] + "x", spec, lens[d["seg"]] + d["frames"])
            h.load()
            helpers[self.id] = h
        h = helpers[self.id]
        prev = orig(h, lens[d["seg"]] + i).convert(im.mode)
        return Image.blend(prev, im, (i + 1) / (d["frames"] + 1))

    K.Segment.render = render


install_dissolve()


def endcard_file():
    key = hashlib.sha256((K.sha256(R.ART) + json.dumps(R.EC, sort_keys=True) + "k06v1").encode()).hexdigest()[:10]
    return R.PREP / f"endcard_{CONCEPT}_{key}_1080x1920_24fps.mkv"


R.endcard_file = endcard_file


def music_path(dur):
    """same placeholder as K06 35 s: the MJ4U-133 25 s bed looped once with a 2 s crossfade, cut to length, 1.5 s fade."""
    if abs(dur - 25.0) < 1e-6:
        return R.MUSIC
    out = R.PREP / f"music_placeholder_{dur:g}s.wav"
    if not out.exists():
        R.PREP.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(R.MUSIC), "-i", str(R.MUSIC), "-filter_complex",
                        f"[1]atrim=start=4,asetpts=PTS-STARTPTS[b];[0][b]acrossfade=d=2[m];"
                        f"[m]atrim=0:{dur},afade=t=out:st={dur - 1.5}:d=1.5", "-ar", "48000", "-ac", "2",
                        "-c:a", "pcm_s16le", str(out)], check=True)
    return out


K.music_path = music_path

_mb = importlib.util.spec_from_file_location("music_bed", ROOT / "marketing/facebook-ads/MJ4U-003-C0/music_bed.py")
MB = importlib.util.module_from_spec(_mb); _mb.loader.exec_module(MB); MB.install(K, RECIPE, R.PREP)   # Lyria score if the recipe names music_src


def prep():
    """name close-up canvas: the real artwork untouched at (0,0) on 2048x2600; rows 2048-2600 = PIL extension of the
    bright sill (K06 shot-4 method), so the names can sit mid-frame, clear of the top caption band and the bottom 35 %."""
    R.PREP.mkdir(parents=True, exist_ok=True)
    art = Image.open(R.ART).convert("RGB")
    A = np.array(art).astype(np.float32)
    ext_h = 2600 - art.height
    streak = np.repeat(A[-8:].mean(axis=0, keepdims=True), ext_h, axis=0)
    stretched = np.array(art.crop((0, art.height - 300, art.width, art.height)).resize((art.width, ext_h), Image.BICUBIC)
                         .filter(ImageFilter.GaussianBlur(40))).astype(np.float32)
    ramp = np.clip(np.arange(ext_h) / 260.0, 0, 1)[:, None, None]
    ext = Image.fromarray(np.clip(streak * (1 - ramp) + stretched * ramp, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))
    canvas = Image.new("RGB", (art.width, 2600))
    canvas.paste(ext, (0, art.height))
    canvas.paste(art, (0, 0))
    canvas.save(R.PREP / f"{CONCEPT}-names-canvas.png")
    # K21 beat 5a memory still, "clearly past grade" (script): 55 % desaturated, warm, lifted blacks, soft vignette
    im = np.array(Image.open(R.MEDIA / "plenx-build/FINAL/ST-S5a.png").convert("RGB")).astype(np.float32)
    lum = (im @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
    im = im * 0.45 + lum * 0.55
    im = im * np.array([1.06, 1.0, 0.86], np.float32)
    im = 28 + im * (215 / 255)
    h, w = im.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    v = 1 - 0.28 * np.clip(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2 - 0.25, 0, 1)
    Image.fromarray(np.clip(im * v[..., None], 0, 255).astype(np.uint8)).save(R.PREP / "ST-S5a-past.png")
    print("prep done:", R.PREP)


def contact_every(step=1.5):
    """one tile every `step` s (timestamped), both arms."""
    r = K.load_recipe(RECIPE)
    for a in r["_arms"].values():
        path = K.out_name(r, a)
        n_all = round(r["duration_s"] * K.FPS)
        picks = [round(i * step * K.FPS) for i in range(int(r["duration_s"] / step) + 1)]
        picks = [min(p, n_all - 1) for p in picks]
        picks = sorted(set(picks))
        tw, th = 216, 384
        sel = "+".join(f"eq(n\\,{n})" for n in picks)
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"select={sel},scale={tw}:{th}", "-fps_mode", "passthrough",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        cols = 8
        rows = (len(picks) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * (th + 26)), (15, 15, 15))
        for i, n in enumerate(picks):
            buf = p.stdout.read(tw * th * 3)
            x, y = (i % cols) * tw, (i // cols) * (th + 26)
            sheet.paste(Image.frombuffer("RGB", (tw, th), buf, "raw", "RGB", 0, 1).copy(), (x, y))
            seg = next(e["seg"] for e in a["tl"] if e["f0"] <= n < e["f1"])
            ImageDraw.Draw(sheet).text((x + 4, y + th + 4), f"{n / K.FPS:5.2f}s f{n} {seg}", font=K.font(K.SHARED["caption"]["font"], 16), fill=(255, 230, 120))
        p.wait()
        outp = path.with_name(path.stem + "-contact.jpg")
        sheet.save(outp, quality=86)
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
        sc = HERE / "rough-selfcheck.json"
        sc.rename(HERE / "rough-selfcheck-35s.json")
    elif cmd == "contact":
        contact_every()
    else:
        print(__doc__)
