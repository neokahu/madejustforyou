#!/usr/bin/env python3
"""K06 arms A and B on PlenxAI (2026-12-01; cine rebuild 2026-12-04: music_bed, dissolve, deglint, end-card fade): same timeline, captions, shot 4, end card and music as the kie
rough cut (gatec/rough_k06.py, which this reuses), with the PlenxAI frames/clips swapped in via plenx-recipe.json.
Output: gatec/cuts/K06-A-plenx.mp4.

  PY=~/.local/share/rea-video/.venv/bin/python3
  [PLENX_RECIPE=plenx-recipe-35s.json] $PY marketing/facebook-ads/MJ4U-003-C0/K06/plenx-build/rough_k06_plenx.py build|check|contact|preview A <frames...>
"""
import importlib.util, json, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("rough_k06", HERE.parent / "gatec/rough_k06.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
K = R.K
# PLENX_RECIPE=plenx-recipe-35s.json selects the 35 s re-time (owner, 2026-12-01: "scenes change too fast")
RECIPE = HERE / os.environ.get("PLENX_RECIPE", "plenx-recipe.json")
K.out_name = lambda r, arm: R.CUTS / f"K06-{arm['id']}-{r['version']}.mp4"
# per-card caption zones (TOP / LOWER, never over a face or the suncatcher), owner 2026-12-03
_cz = importlib.util.spec_from_file_location("caption_zones", R.ROOT / "marketing/facebook-ads/MJ4U-003-C0/caption_zones.py")
CZ = importlib.util.module_from_spec(_cz); _cz.loader.exec_module(CZ); CZ.install(K)


def music_path(dur):
    """25 s: the round's placeholder bed. Other lengths: that bed looped once with a 2 s crossfade, cut to length,
    1.5 s fade out (still a placeholder)."""
    if abs(dur - 25.0) < 1e-6:
        return R.MUSIC
    out = R.PREP / f"music_placeholder_{dur:g}s.wav"
    if not out.exists():
        import subprocess
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(R.MUSIC), "-i", str(R.MUSIC), "-filter_complex",
                        f"[1]atrim=start=4,asetpts=PTS-STARTPTS[b];[0][b]acrossfade=d=2[m];"
                        f"[m]atrim=0:{dur},afade=t=out:st={dur - 1.5}:d=1.5", "-ar", "48000", "-ac", "2",
                        "-c:a", "pcm_s16le", str(out)], check=True)
    return out


K.music_path = music_path

_mb = importlib.util.spec_from_file_location("music_bed", R.ROOT / "marketing/facebook-ads/MJ4U-003-C0/music_bed.py")
MB = importlib.util.module_from_spec(_mb); _mb.loader.exec_module(MB); MB.install(K, RECIPE, R.PREP)   # Lyria score if the recipe names music_src

_RJ = json.loads(RECIPE.read_text())
if (_RJ.get("endcard") or {}).get("zoom"):      # 2026-12-04 camera-plan: end card push 3% (was 6%)
    R.EC["zoom"] = list(_RJ["endcard"]["zoom"])


def deglint(im, c, r=110, k=61, amount=0.85):
    """soften an additive white starburst (S5b brass buckle, 2026-12-04): inside radius r of c (source px), the rise of
    min(R,G,B) above the local glint-free background (morphological opening) is subtracted from all channels with a
    radial falloff; the clipped core is inpainted. Colour structure (brass, collar) stays; the panel is far outside r."""
    import cv2
    import numpy as np
    from PIL import Image
    a = np.array(im.convert("RGB")).astype(np.float32)
    x0, y0 = max(0, c[0] - r), max(0, c[1] - r)
    x1, y1 = min(a.shape[1], c[0] + r), min(a.shape[0], c[1] + r)
    p = a[y0:y1, x0:x1]
    mn = p.min(axis=2)
    bgmn = cv2.GaussianBlur(cv2.morphologyEx(mn, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))), (0, 0), 8)
    ex = np.clip(mn - bgmn - 8, 0, None)
    yy, xx = np.mgrid[y0:y1, x0:x1]
    rad = np.clip(1 - (np.hypot(xx - c[0], yy - c[1]) / r) ** 2, 0, 1)
    q = np.clip(p - (amount * rad * ex)[..., None], 0, 255).astype(np.uint8)
    core = ((mn > 215) & (rad > 0.3)).astype(np.uint8) * 255
    if core.any():
        core = cv2.dilate(core, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
        fill = cv2.inpaint(q, core, 9, cv2.INPAINT_TELEA)
        mf = cv2.GaussianBlur(core.astype(np.float32) / 255, (0, 0), 3)[..., None]
        q = q * (1 - mf) + fill * mf
    a[y0:y1, x0:x1] = q
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def reframe(seg, i, im, rf):
    """2026-12-05 K06 S5a: edit crop at zoom >= 1.0 (replaces the 2026-12-04 shrink + mirrored blurred fill, which the
    owner rejected). "reframe": {"keys": [[t_src, z], ...], "sy_cap": px, "sx0": px}: z is eased (cosine) between keys
    on source time; the crop window (1080/z x 1920/z) is bottom-anchored (sy0 = H(1 - 1/z)) so the picture lifts while
    it pushes, until sy0 reaches sy_cap (keeps the heads in frame); then it holds sy0. sx0 fixes the left edge.
    Lifts a held panel that the generated push carries down out of the LOWER caption zone for as long as the faces
    allow. z = 1 leaves the frame untouched; z < 1 is refused."""
    import math
    from PIL import Image
    t = seg.spec.get("in_s", 0.0) + i * seg.spec.get("speed", 1.0) / K.FPS
    keys = rf["keys"]
    if t <= keys[0][0]:
        z = keys[0][1]
    elif t >= keys[-1][0]:
        z = keys[-1][1]
    else:
        j = next(j for j in range(len(keys) - 1) if keys[j][0] <= t <= keys[j + 1][0])
        (t0, z0), (t1, z1) = keys[j], keys[j + 1]
        u = (1 - math.cos(math.pi * (t - t0) / (t1 - t0))) / 2
        z = z0 + (z1 - z0) * u
    if z < 1.0 - 1e-9:
        raise RuntimeError(f"segment {seg.id}: reframe zoom {z:.3f} below 1.0 (no shrink, owner 2026-12-05)")
    if z <= 1.0001:
        return im
    W, H = im.size
    cw, ch = W / z, H / z
    sy0 = min(H - ch, rf.get("sy_cap", H))
    sx0 = min(max(0.0, rf.get("sx0", (W - cw) / 2)), W - cw)
    return im.resize((W, H), Image.LANCZOS, box=(sx0, sy0, sx0 + cw, sy0 + ch))


def install_segment_fx():
    """segment spec extras (ported from K09/plenx-build/rough_k09_plenx.py + 2026-12-04 K06 cine rebuild):
    "deglint": {"c": [x, y], "r": px}   soften a starburst glint on a clip (source px), before the move
    "dissolve_from": {"seg": id, "frames": N}   blend the first N frames over the named body segment's continuation
                                        (its source played N frames past its timeline end; needs that much handle)
    "fade_out_s": s                     fade to black over the segment's last s seconds (end card)
    "reframe": {...}                    edit crop at zoom >= 1.0 on source time (see reframe)"""
    from PIL import Image
    lens = {e["seg"]: round((e["end_s"] - e["start_s"]) * K.FPS) for e in _RJ["body_timeline"]}
    orig_base, orig_render = K.Segment.base, K.Segment.render
    helpers = {}

    def base(self, i):
        im = orig_base(self, i)
        d = self.spec.get("deglint")
        return deglint(im, d["c"], d.get("r", 110)) if d and self.type == "clip" else im

    def render(self, i):
        im = orig_render(self, i)
        d = self.spec.get("dissolve_from")
        if d and i < d["frames"]:
            if self.id not in helpers:
                spec = dict(_RJ["segments"][d["seg"]])
                spec.pop("out_s", None)
                h = K.Segment(d["seg"] + "x", spec, lens[d["seg"]] + d["frames"])
                h.load()
                helpers[self.id] = h
            prev = orig_render(helpers[self.id], lens[d["seg"]] + i).convert(im.mode)
            im = Image.blend(prev, im, (i + 1) / (d["frames"] + 1))
        elif d and i == d["frames"]:
            helpers.pop(self.id, None)
        rf = self.spec.get("reframe")
        if rf:
            im = reframe(self, i, im, rf)
        fo = self.spec.get("fade_out_s")
        if fo:
            nf = round(fo * K.FPS)
            k = self.n - 1 - i
            if k < nf:
                g = (k + 1) / (nf + 1)
                im = Image.blend(Image.new(im.mode, im.size, (0, 0, 0, 255) if im.mode == "RGBA" else (0, 0, 0)), im, g)
        return im

    K.Segment.base, K.Segment.render = base, render


install_segment_fx()

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "-h"
    if cmd == "build":
        K.build(RECIPE)
    elif cmd == "preview":
        d = Path(os.environ.get("ROUGH_PREVIEW_DIR", "/tmp/rough-preview")); d.mkdir(parents=True, exist_ok=True)
        K.build(RECIPE, [sys.argv[2]], [int(x) for x in sys.argv[3:]], preview_dir=d)
        print("preview frames in", d)
    elif cmd == "check":
        K.check(RECIPE)
    elif cmd == "contact":
        R.RECIPE = RECIPE
        R.contact_per_shot()
        K.contact(RECIPE)
    else:
        print(__doc__)
