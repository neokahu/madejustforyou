#!/usr/bin/env python3
"""K09 35 s rough cut on the PlenxAI clips (2026-12-03), built exactly like K06 (K06/plenx-build/rough_k06_plenx.py):
reuses K06/gatec/rough_k06.py (and through it the MJ4U-133 edit kit) for timeline, moves, captions (Arial Bold 76,
outline + shadow), encode, music placeholder and self-check; swaps in this concept's artwork, media folder and recipe.
Both arms open on S1B (owner 2026-12-02: S1A dropped); they differ only in the hook caption.

  PY=~/.local/share/rea-video/.venv/bin/python3
  $PY marketing/facebook-ads/MJ4U-003-C0/K09/plenx-build/rough_k09_plenx.py prep|build|check|contact|sheet
  $PY ... preview A <frames...>
Deterministic: no random input.
"""
import importlib.util, json, os, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

CONCEPT = "K09"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
spec = importlib.util.spec_from_file_location("rough_k06", ROOT / "marketing/facebook-ads/MJ4U-003-C0/K06/gatec/rough_k06.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
K = R.K

RECIPE = HERE / os.environ.get("PLENX_RECIPE", "plenx-recipe-35s.json")
R.MEDIA = ROOT / f"products/suncatcher-dog-memorial/ads/MJ4U-003-C0/{CONCEPT}/gatec"
R.CUTS = R.MEDIA / "cuts"
R.PREP = R.CUTS / "_prep"
R.ART = ROOT / f"products/suncatcher-dog-memorial/ads/MJ4U-003-C0/designs/{CONCEPT}.png"
R.RECIPE = RECIPE
K.SHARED["out_dir"] = str(R.CUTS)
K.OUT_DIR = R.CUTS
K.KIT_DIR = R.PREP
K.out_name = lambda r, arm: R.CUTS / f"{CONCEPT}-{arm['id']}-{r['version']}.mp4"
# per-card caption zones (TOP / LOWER, never over a face or the suncatcher), owner 2026-12-03
_cz = importlib.util.spec_from_file_location("caption_zones", ROOT / "marketing/facebook-ads/MJ4U-003-C0/caption_zones.py")
CZ = importlib.util.module_from_spec(_cz); _cz.loader.exec_module(CZ); CZ.install(K)


def install_dissolve():
    """camera-plan.md: one 0.4 s cross dissolve S7 -> S8 (time jump). A segment spec with
    "dissolve_from": {"seg": "S7", "frames": 10} blends its first N frames over the named segment's continuation
    (that segment's source played N frames past its timeline end; it needs that much handle in the clip)."""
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
    import hashlib
    key = hashlib.sha256((K.sha256(R.ART) + json.dumps(R.EC, sort_keys=True) + "v1").encode()).hexdigest()[:10]
    return R.PREP / f"endcard_{CONCEPT}_{key}_1080x1920_24fps.mkv"


R.endcard_file = endcard_file
K.build_endcard = R.build_endcard   # uses R.ART / R.PREP / R.endcard_file


def music_path(dur):
    """same placeholder as K06 35 s: the MJ4U-133 25 s bed looped once with a 2 s crossfade, cut, 1.5 s fade out."""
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
    """name close-up canvas, same method as K06: the real export untouched at (0,0) on 2048x3000; rows below = PIL
    extension of the bright sill (so the portrait crop has picture under the panel)."""
    R.PREP.mkdir(parents=True, exist_ok=True)
    art = Image.open(R.ART).convert("RGB")
    A = np.array(art).astype(np.float32)
    ext_h = 3000 - art.height
    streak = np.repeat(A[-8:].mean(axis=0, keepdims=True), ext_h, axis=0)
    stretched = np.array(art.crop((0, art.height - 300, art.width, art.height)).resize((art.width, ext_h), Image.BICUBIC)
                         .filter(ImageFilter.GaussianBlur(40))).astype(np.float32)
    ramp = np.clip(np.arange(ext_h) / 260.0, 0, 1)[:, None, None]
    ext = Image.fromarray(np.clip(streak * (1 - ramp) + stretched * ramp, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))
    canvas = Image.new("RGB", (art.width, 3000))
    canvas.paste(ext, (0, art.height))
    canvas.paste(art, (0, 0))
    canvas.save(R.PREP / f"{CONCEPT}-shot4-canvas.png")
    print("prep done:", R.PREP)


def sheet(step=1.5):
    """index sheet: one frame every `step` s plus the last frame, timestamped."""
    r = K.load_recipe(RECIPE)
    for k, a in r["_arms"].items():
        path = K.out_name(r, a)
        n_tot = K.NFR
        picks = sorted(set([round(i * step * K.FPS) for i in range(int(n_tot / K.FPS / step) + 1)] + [n_tot - 1]))
        picks = [n for n in picks if n < n_tot]
        tw, th = 216, 384
        sel = "+".join(f"eq(n\\,{n})" for n in picks)
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"select={sel},scale={tw}:{th}", "-fps_mode", "passthrough",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        cols = 8
        rows = (len(picks) + cols - 1) // cols
        sh = Image.new("RGB", (cols * tw, rows * (th + 28)), (20, 20, 20))
        for i, n in enumerate(picks):
            buf = p.stdout.read(tw * th * 3)
            x, y = (i % cols) * tw, (i // cols) * (th + 28)
            sh.paste(Image.frombuffer("RGB", (tw, th), buf, "raw", "RGB", 0, 1).copy(), (x, y))
            ImageDraw.Draw(sh).text((x + 6, y + th + 5), f"{n / K.FPS:5.2f}s  f{n}", font=K.font(K.SHARED["caption"]["font"], 16), fill=(255, 230, 120))
        p.wait()
        outp = path.with_name(path.stem + "-contact.jpg")
        sh.save(outp, quality=86)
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
        (HERE / "rough-selfcheck.json").rename(HERE / "rough-selfcheck-35s.json")
    elif cmd == "contact":
        K.contact(RECIPE)
    elif cmd == "sheet":
        sheet()
    else:
        print(__doc__)
