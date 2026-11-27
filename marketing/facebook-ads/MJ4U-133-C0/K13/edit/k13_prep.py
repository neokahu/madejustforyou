#!/usr/bin/env python3
"""K13-only pre-pass for the rough cut (role 06). Reads the "prep" block of K13/edit/rough-recipe.json.

2026-11-26 rewrite (no-overlay ruling): the old "clean" step (inpaint the generated ornament under a render) is
gone; generated ornaments are used as generated. Three steps remain, things the shared kit can't do:

  defocus -> soft depth of field on part of a still (1Ba: the plan wants the hanging ornament soft above the sharp
             bed and collar). A vertical ramp mask (sharp below y1, full blur above y0) mixes a Gaussian-blurred copy
             with the original. Nothing is pasted: the generated ornament stays the generated ornament.
  defocus_clip -> the same ramp on every frame of a clip (2026-11-26 'no stills': 1Ba is now an i2v clip), lossless
             FFV1 at the source size. The bg step is no longer used (B4 is now a generated i2v clip).
  reframe -> a keyframed crop of a clip (B3), written lossless (FFV1, same frame count and fps, so the kit's
             in_s/out_s still index the original take). The kit's own move has only start/end keys; B3 needs the
             crop to hold high while Mom's face rises through the top caption band, then follow it (see recipe
             notes). Crop keys {t (source s), x0, y0} in source px are piecewise linear; the crop is w/zoom wide.
  clone   -> tracked inpaint of a small generated artefact on a clip (B3-v6: Mom's ring; owner rule Mom
             bare-handed). Only the masked ellipse changes; lossless FFV1, frame-indexed like the source.
  bg      -> the B4 background canvas: cover-fit of an ORNAMENT-FREE passed plate (FF-B6-plate-t1), blurred and
             dimmed, for the pan over the real render (B4 is a dedicated render-only product shot; the render itself
             is placed by the kit as an overlay at the scale in the recipe).

Deterministic: same inputs -> same pixels. Outputs go to products/.../ROUGH-CUTS/_K13/ (gitignored).
Run from the repo root:
  ~/.local/share/rea-video/.venv/bin/python3 marketing/facebook-ads/MJ4U-133-C0/K13/edit/k13_prep.py \
      marketing/facebook-ads/MJ4U-133-C0/K13/edit/rough-recipe.json
"""
import hashlib, json, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter, ImageEnhance

ROOT = Path(__file__).resolve().parents[5]


def rp(p):
    p = Path(p)
    return p if p.is_absolute() else ROOT / p


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]


def defocus(spec):
    im = Image.open(rp(spec["src"])).convert("RGB")
    bl = im.filter(ImageFilter.GaussianBlur(spec["radius"]))
    y0, y1 = spec["y_full"], spec["y_sharp"]        # full blur at y <= y0, sharp at y >= y1
    ys = np.arange(im.height, dtype=np.float32)
    w = np.clip((y1 - ys) / max(1, y1 - y0), 0, 1)[:, None, None]
    out = (np.asarray(bl, np.float32) * w + np.asarray(im, np.float32) * (1 - w)).round().astype(np.uint8)
    dst = rp(spec["out"]); dst.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out).save(dst, quality=95, subsampling=0)
    print("defocus", dst.relative_to(ROOT), "src", sha(rp(spec["src"])), "out", sha(dst))


def defocus_clip(spec):
    """2026-11-26 (no stills): the same vertical-ramp defocus as defocus(), on every frame of a clip (1Ba i2v).
    Lossless FFV1 at the source size, same frame count and fps, so in_s/out_s still index the original take."""
    import subprocess
    src, dst = rp(spec["src"]), rp(spec["out"])
    dst.parent.mkdir(parents=True, exist_ok=True)
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                    "stream=width,height,r_frame_rate", "-of", "json", str(src)],
                                   check=True, capture_output=True, text=True).stdout)["streams"][0]
    w, h = pr["width"], pr["height"]
    a, b = pr["r_frame_rate"].split("/"); fps = int(a) // int(b)
    y0, y1 = spec["y_full"], spec["y_sharp"]
    ys = np.arange(h, dtype=np.float32)
    wt = np.clip((y1 - ys) / max(1, y1 - y0), 0, 1)[:, None, None]
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps),
                            "-i", "-", "-c:v", "ffv1", "-level", "3", "-pix_fmt", "rgb24", str(dst)], stdin=subprocess.PIPE)
    n, sz = 0, w * h * 3
    while True:
        buf = dec.stdout.read(sz)
        if len(buf) < sz:
            break
        im = Image.fromarray(np.frombuffer(buf, np.uint8).reshape(h, w, 3))
        bl = im.filter(ImageFilter.GaussianBlur(spec["radius"]))
        out = (np.asarray(bl, np.float32) * wt + np.asarray(im, np.float32) * (1 - wt)).round().astype(np.uint8)
        enc.stdin.write(out.tobytes())
        n += 1
    dec.wait(); enc.stdin.close(); enc.wait()
    print("defocus_clip", dst.relative_to(ROOT), n, "frames", "src", sha(src))


def reframe(spec):
    import subprocess
    import cv2
    src, dst = rp(spec["src"]), rp(spec["out"])
    dst.parent.mkdir(parents=True, exist_ok=True)
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                    "stream=width,height,r_frame_rate", "-of", "json", str(src)],
                                   check=True, capture_output=True, text=True).stdout)["streams"][0]
    w, h = pr["width"], pr["height"]
    a, b = pr["r_frame_rate"].split("/"); fps = int(a) // int(b)
    OW, OH = spec.get("size", [1080, 1920])
    cw, ch = w / spec["zoom"], h / spec["zoom"]
    keys = spec["keys"]

    def at(t, f):
        if t <= keys[0]["t"]:
            return keys[0][f]
        for k0, k1 in zip(keys, keys[1:]):
            if k0["t"] <= t <= k1["t"]:
                return k0[f] + (k1[f] - k0[f]) * (t - k0["t"]) / (k1["t"] - k0["t"])
        return keys[-1][f]

    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(fps),
                            "-i", "-", "-c:v", "ffv1", "-level", "3", "-pix_fmt", "rgb24", str(dst)], stdin=subprocess.PIPE)
    n, sz = 0, w * h * 3
    while True:
        buf = dec.stdout.read(sz)
        if len(buf) < sz:
            break
        im = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
        t = n / fps
        x0 = min(max(at(t, "x0"), 0), w - cw); y0 = min(max(at(t, "y0"), 0), h - ch)
        M = np.float32([[OW / cw, 0, -x0 * OW / cw], [0, OH / ch, -y0 * OH / ch]])
        out = cv2.warpAffine(im, M, (OW, OH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        enc.stdin.write(out.tobytes())
        n += 1
    dec.wait(); enc.stdin.close(); enc.wait()
    print("reframe", dst.relative_to(ROOT), n, "frames", "src", sha(src))


def clone(spec):
    """2026-11-26 (owner: Mom bare-handed in K13): remove a small generated artefact (B3-v6: the thin silver ring on
    Mom's left ring finger, ~10-15 px at 720 wide) by OpenCV inpaint inside a tracked, rotated ellipse. The track is
    piecewise-linear keys {f (source frame), x, y} in source px (smoothed from a bright/low-saturation pixel detector,
    stored in the recipe so the clean is reproducible). Only the masked pixels change; nothing is pasted. Lossless
    FFV1 at the source size, same frame count and fps, so in_s/out_s still index the original take."""
    import subprocess
    import cv2
    src, dst = rp(spec["src"]), rp(spec["out"])
    dst.parent.mkdir(parents=True, exist_ok=True)
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                    "stream=width,height,r_frame_rate", "-of", "json", str(src)],
                                   check=True, capture_output=True, text=True).stdout)["streams"][0]
    w, h = pr["width"], pr["height"]
    a, b = pr["r_frame_rate"].split("/"); fps = int(a) // int(b)
    keys = spec["keys"]; ax = tuple(spec["axes"]); ang = spec.get("angle", 0); off = spec.get("offset", [0, 0])
    rad = spec.get("radius", 5)

    def at(n, k):
        if n <= keys[0]["f"]:
            return keys[0][k]
        for k0, k1 in zip(keys, keys[1:]):
            if k0["f"] <= n <= k1["f"]:
                return k0[k] + (k1[k] - k0[k]) * (n - k0["f"]) / (k1["f"] - k0["f"])
        return keys[-1][k]

    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(fps),
                            "-i", "-", "-c:v", "ffv1", "-level", "3", "-pix_fmt", "rgb24", str(dst)], stdin=subprocess.PIPE)
    n, sz = 0, w * h * 3
    while True:
        buf = dec.stdout.read(sz)
        if len(buf) < sz:
            break
        im = np.frombuffer(buf, np.uint8).reshape(h, w, 3).copy()
        mask = np.zeros((h, w), np.uint8)
        cx, cy = at(n, "x") + off[0], at(n, "y") + off[1]
        cv2.ellipse(mask, (int(round(cx)), int(round(cy))), ax, ang, 0, 360, 255, -1)
        out = cv2.inpaint(im, mask, rad, cv2.INPAINT_TELEA)
        enc.stdin.write(out.tobytes())
        n += 1
    dec.wait(); enc.stdin.close(); enc.wait()
    print("clone", dst, n, "frames", "src", sha(src))


def bg(spec):
    im = Image.open(rp(spec["src"])).convert("RGB")
    W, H = spec["size"]
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(spec.get("blur", 30)))
    im = ImageEnhance.Brightness(im).enhance(1 - spec.get("dim", 0.25))
    out = rp(spec["out"]); out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out)
    print("bg", out.relative_to(ROOT), im.size, "src", sha(rp(spec["src"])), "out", sha(out))


if __name__ == "__main__":
    r = json.loads(Path(sys.argv[1]).read_text())
    p = r["prep"]
    for d in p.get("defocus", []):
        defocus(d)
    for d in p.get("defocus_clip", []):
        defocus_clip(d)
    for c in p.get("reframe", []):
        reframe(c)
    for c in p.get("clone", []):
        clone(c)
    for b in p.get("bg", []):
        bg(b)
