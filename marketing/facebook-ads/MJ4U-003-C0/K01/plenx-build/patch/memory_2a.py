#!/usr/bin/env python3
"""K01 2a memory layer: Maple as a black-and-white, 70 % see-through memory lying in the sun patch for the whole shot
(owner 2026-12-02), Sam passing in front of her where he crosses her. Same method as CLIP-2a-v2-memory-bw2.mp4:
  ghost = memory/ghost-bw-key.png (Maple keyed from a GPT Image 2 green-screen edit, B&W) through
          memory/mask-dog-key-bowl.png (bowl cut out so it stays in front), both on the 1080x1920 KIE-GPT2-2a-v2 grid;
  alpha 0.70, fade in 0.2-0.8 s, then held;
  occlusion: the camera is locked, so a per-pixel median of the clip is the clean room; wherever a frame differs from
          it inside the dog area (Sam's legs), the ghost is hidden there (dilated + feathered).
A cine start frame is a Seedream edit, so the room may sit a few pixels off the old grid: --shift dx dy --scale s maps
the ghost grid onto the clip (measure with --measure, which template-matches the bowl).

  PY=~/.local/share/rea-video/.venv/bin/python3
  $PY memory_2a.py --measure <start_frame.png>
  $PY memory_2a.py <in.mp4> <out.mp4> [--shift dx dy] [--scale s] [--alpha 0.7] [--bowl x0 y0 x1 y1]
  cine t2 (relit frame moved the sun patch below the bowl): --shift -10 150 --scale 1.04 --bowl <measured>
"""
import subprocess, sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
MEM = ROOT / "products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K01/gatec/plenx-build/memory"
OLD = ROOT / "products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K01/gatec/plenx-build/KIE-GPT2-2a-v2.png"


def bowl_box(mask_dog, mask_bowl):
    """the bowl = pixels in the dog mask but not in the bowl-cut mask."""
    b = (mask_dog > 127) & (mask_bowl < 128)
    ys, xs = np.nonzero(b)
    return xs.min(), ys.min(), xs.max(), ys.max()


def measure(frame_path):
    old = cv2.resize(cv2.imread(str(OLD)), (1080, 1920), interpolation=cv2.INTER_AREA)
    new = cv2.resize(cv2.imread(str(frame_path)), (1080, 1920), interpolation=cv2.INTER_AREA)
    md = cv2.imread(str(MEM / "mask-dog-key.png"), 0)
    mb = cv2.imread(str(MEM / "mask-dog-key-bowl.png"), 0)
    x0, y0, x1, y1 = bowl_box(md, mb)
    pad = 30
    tpl = cv2.cvtColor(old[y0 - pad:y1 + pad, x0 - pad:x1 + pad], cv2.COLOR_BGR2GRAY)
    g = cv2.cvtColor(new, cv2.COLOR_BGR2GRAY)
    best = None
    for s in np.linspace(0.9, 1.1, 21):
        t = cv2.resize(tpl, None, fx=s, fy=s)
        # edges match across a relight better than raw luma
        r = cv2.matchTemplate(cv2.Canny(g, 40, 120), cv2.Canny(t, 40, 120), cv2.TM_CCOEFF_NORMED)
        _, v, _, loc = cv2.minMaxLoc(r)
        if best is None or v > best[0]:
            best = (v, s, loc)
    v, s, (lx, ly) = best
    cx_old, cy_old = (x0 + x1) / 2, (y0 + y1) / 2
    cx_new = lx + (x1 - x0 + 2 * pad) * s / 2
    cy_new = ly + (y1 - y0 + 2 * pad) * s / 2
    print(f"bowl old centre ({cx_old:.0f},{cy_old:.0f}) new ({cx_new:.0f},{cy_new:.0f}) scale {s:.3f} score {v:.3f}")
    print(f"--shift {cx_new - s * cx_old:.1f} {cy_new - s * cy_old:.1f} --scale {s:.3f}")


def run(src, dst, shift=(0.0, 0.0), scale=1.0, alpha=0.70, bowl=None):
    cap = cv2.VideoCapture(str(src))
    fps = cap.get(cv2.CAP_PROP_FPS)
    frames = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        frames.append(f)
    H, W = frames[0].shape[:2]
    k = W / 1080.0
    M = np.float32([[scale * k, 0, shift[0] * k], [0, scale * k, shift[1] * k]])
    ghost = cv2.warpAffine(cv2.imread(str(MEM / "ghost-bw-key.png")), M, (W, H), flags=cv2.INTER_LINEAR)
    if bowl:   # ghost moved off the old bowl: full-dog mask, then the clip's own bowl (ellipse x0 y0 x1 y1) stays in front
        mask = cv2.warpAffine(cv2.imread(str(MEM / "mask-dog-key.png"), 0), M, (W, H), flags=cv2.INTER_LINEAR)
        b = np.zeros((H, W), np.uint8)
        bx0, by0, bx1, by1 = [int(v * k) for v in bowl]
        cv2.ellipse(b, ((bx0 + bx1) // 2, (by0 + by1) // 2), ((bx1 - bx0) // 2, (by1 - by0) // 2), 0, 0, 360, 255, -1)
        mask = mask.astype(np.float32) / 255.0 * (1 - cv2.GaussianBlur(b.astype(np.float32) / 255, (0, 0), 2 * k))
    else:
        mask = cv2.warpAffine(cv2.imread(str(MEM / "mask-dog-key-bowl.png"), 0), M, (W, H), flags=cv2.INTER_LINEAR)
        mask = mask.astype(np.float32) / 255.0
    area = cv2.dilate((mask > 0.05).astype(np.uint8), np.ones((int(41 * k),) * 2, np.uint8)) > 0
    bg = np.median(np.stack(frames[::3]), axis=0).astype(np.float32)
    ker = np.ones((int(15 * k),) * 2, np.uint8)
    out = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                            "-r", f"{fps}", "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "slow",
                            "-pix_fmt", "yuv420p", str(dst)], stdin=subprocess.PIPE)
    g = ghost.astype(np.float32)
    for i, f in enumerate(frames):
        t = i / fps
        a = alpha * float(np.clip((t - 0.2) / 0.6, 0, 1))
        ff = f.astype(np.float32)
        diff = np.abs(ff - bg).max(axis=2)
        occ = ((diff > 28) & area).astype(np.uint8)
        occ = cv2.morphologyEx(occ, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        occ = cv2.dilate(occ, ker)
        occ = cv2.GaussianBlur(occ.astype(np.float32), (0, 0), 4 * k)
        m = (mask * (1 - np.clip(occ, 0, 1)) * a)[..., None]
        o = ff * (1 - m) + g * m
        out.stdin.write(np.clip(o, 0, 255).astype(np.uint8).tobytes())
    out.stdin.close()
    out.wait()
    print("wrote", dst, len(frames), "frames", f"{W}x{H}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--measure":
        measure(a[1])
        sys.exit()
    sh = (float(a[a.index("--shift") + 1]), float(a[a.index("--shift") + 2])) if "--shift" in a else (0.0, 0.0)
    sc = float(a[a.index("--scale") + 1]) if "--scale" in a else 1.0
    al = float(a[a.index("--alpha") + 1]) if "--alpha" in a else 0.70
    bw = [float(v) for v in a[a.index("--bowl") + 1:a.index("--bowl") + 5]] if "--bowl" in a else None
    run(a[0], a[1], sh, sc, al, bw)
