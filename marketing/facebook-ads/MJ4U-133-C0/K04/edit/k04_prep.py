#!/usr/bin/env python3
"""K04-only pre-pass for the rough cut (role 06). Builds the one derived source the shared kit (edit-kit/rough.py,
read-only) cannot make itself. Driven by the recipe's "k04_prep" list.

Owner rulings 2026-11-26: NO render pasted over any generated ornament; NO still images except the end card.
So the 1B split still and the B2 still+move sprites are retired. What is left:

  * screen_clip - B2: the generated clip K04-B2-r2v-v1 has a flat green phone screen. The REAL personalizer screen
                  recording is keyed onto it, frame by frame:
                    - track: per frame, the green screen's bbox inside a search window (top edge, left edge, right edge
                      from the unoccluded top rows, bottom edge from the unoccluded left column), then a least-squares
                      line per edge over all frames (the phone barely moves: a slow in-camera push-in), so the screen
                      never jitters;
                    - screen: before = recording 0.0 s with the cursor patched from the clean 10.0 s frame; after =
                      10.0 s (round glasses selected, preview Grandpa wearing them); cover fit to the tracked box;
                      2-frame dissolve at `swap_frame` (source frame index);
                    - matte: soft green key (g - max(r, b)), so the finger, the notch and the rounded corners stay on
                      top; green spill on the finger edge is clamped (g <= max(r, b)).
                  Writes a lossless RGB intermediate (libx264rgb -qp 0) the recipe uses as the B2 clip source.

Rebuild:  $PY marketing/facebook-ads/MJ4U-133-C0/K04/edit/k04_prep.py <recipe>   then   rough.py build <recipe>
Deterministic (no randomness). Needs Pillow, numpy, opencv-python (rea-video venv) and ffmpeg.
"""
import json, subprocess, sys
from io import BytesIO
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[5]


def rp(p):
    p = Path(p)
    return p if p.is_absolute() else ROOT / p


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate",
                        "-of", "json", str(path)], capture_output=True, text=True, check=True)
    st = json.loads(r.stdout)["streams"][0]
    a, b = st["r_frame_rate"].split("/")
    return st["width"], st["height"], f"{a}/{b}"


def read_frames(path, w, h):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out = []
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3:
            break
        out.append(np.frombuffer(b, np.uint8).reshape(h, w, 3))
    p.wait()
    return out


def green(a, thr=50):
    a = a.astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return (g > 120) & (g - r > thr) & (g - b > thr)


def grab(mov, t):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", str(mov), "-frames:v", "1", "-f", "image2pipe",
                        "-vcodec", "png", "-"], capture_output=True, check=True)
    return Image.open(BytesIO(p.stdout)).convert("RGB")


def job_screen_clip(spec):
    src = rp(spec["clip"])
    w, h, rate = probe(src)
    frames = read_frames(src, w, h)
    X0, Y0, X1, Y1 = spec["search"]
    edges = []
    for a in frames:
        m = green(a[Y0:Y1, X0:X1])
        ys, xs = np.nonzero(m)
        top, left = ys.min(), xs.min()
        right = np.nonzero(m[top + 20:top + 100].any(0))[0].max() + 1
        bot = np.nonzero(m[:, left:left + 30].any(1))[0].max() + 1
        edges.append((left + X0, top + Y0, right + X0, bot + Y0))
    E = np.array(edges, float)
    n = np.arange(len(E))
    fit = np.stack([np.polyval(np.polyfit(n, E[:, k], 1), n) for k in range(4)], 1)
    resid = np.abs(fit - E).max(0)
    print(f"  track: {len(E)} frames, box f0 {np.round(fit[0], 1).tolist()} -> f{len(E) - 1} {np.round(fit[-1], 1).tolist()}, "
          f"max residual l/t/r/b {np.round(resid, 1).tolist()} px")

    mov = rp(spec["recording"])
    before, after = grab(mov, spec["before_t"]), grab(mov, spec["after_t"])
    for box in spec.get("cursor_patch", []):
        before.paste(after.crop(tuple(box)), tuple(box[:2]))
    scr = [np.asarray(before).astype(np.float32), np.asarray(after).astype(np.float32)]
    sh0, sw0 = scr[0].shape[:2]
    s0 = max((fit[0, 2] - fit[0, 0]) / sw0, (fit[0, 3] - fit[0, 1]) / sh0) * 1.02   # pre-shrink (area) close to final size
    scr = [cv2.resize(x, (round(sw0 * s0), round(sh0 * s0)), interpolation=cv2.INTER_AREA) for x in scr]
    sh, sw = scr[0].shape[:2]
    gain = spec.get("screen_gain", 0.93)
    soft = spec.get("screen_blur", 0.6)
    k0, k1 = spec.get("key", [30, 80])
    swap, dis = spec["swap_frame"], spec.get("swap_frames", 2)

    out = rp(spec["out"]); out.parent.mkdir(parents=True, exist_ok=True)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", rate,
                            "-i", "-", "-c:v", "libx264rgb", "-qp", "0", "-preset", "veryfast", str(out)], stdin=subprocess.PIPE)
    for i, a in enumerate(frames):
        l, t, r, b = fit[i]
        bw, bh = r - l, b - t
        s = max(bw / sw, bh / sh)                         # cover fit, centred on the box
        tx, ty = l + (bw - sw * s) / 2, t + (bh - sh * s) / 2
        M = np.float32([[s, 0, tx], [0, s, ty]])
        u = min(1.0, max(0.0, (i - swap + 1) / dis))       # 0 = before, 1 = after
        img = scr[0] * (1 - u) + scr[1] * u
        warped = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
        if soft > 0:
            warped = cv2.GaussianBlur(warped, (0, 0), soft)
        warped *= gain
        f = a.astype(np.float32)
        kk = f[..., 1] - np.maximum(f[..., 0], f[..., 2])
        alpha = np.clip((kk - k0) / (k1 - k0), 0, 1)
        box = np.zeros((h, w), np.float32)
        cv2.rectangle(box, (int(l) - 4, int(t) - 4), (int(r) + 4, int(b) + 4), 1.0, -1)
        alpha = np.maximum(alpha, cv2.dilate(alpha, np.ones((3, 3), np.uint8)) * 0.85)   # 1 px choke: eats the mixed fringe
        alpha = cv2.GaussianBlur(alpha, (0, 0), 0.9)                                    # soften the stair-stepped 720p edge
        alpha *= box
        fg = f.copy()
        wide = np.zeros((h, w), np.uint8)
        cv2.rectangle(wide, (int(l) - 14, int(t) - 14), (int(r) + 14, int(b) + 14), 1, -1)
        edge = (wide > 0) & (kk > 0)             # despill the bezel/finger fringe just outside the screen too
        fg[..., 1] = np.where(edge, np.minimum(f[..., 1], np.maximum(f[..., 0], f[..., 2])), f[..., 1])
        o = fg * (1 - alpha[..., None]) + warped * alpha[..., None]
        enc.stdin.write(o.clip(0, 255).astype(np.uint8).tobytes())
    enc.stdin.close()
    if enc.wait() != 0:
        sys.exit("encode failed")
    print(f"  wrote {out.relative_to(ROOT)} ({len(frames)} frames, swap at source frame {swap}-{swap + dis - 1})")


JOBS = {"screen_clip": job_screen_clip}


def main():
    recipe = json.loads(rp(sys.argv[1]).read_text())
    only = set(sys.argv[2:])
    for job in recipe["k04_prep"]:
        if only and job["id"] not in only:
            continue
        print("job", job["id"], job["kind"])
        JOBS[job["kind"]](job)


if __name__ == "__main__":
    main()
