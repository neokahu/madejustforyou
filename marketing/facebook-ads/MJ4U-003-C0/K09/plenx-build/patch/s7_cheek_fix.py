#!/usr/bin/env python3
"""K09 S7 (CLIP-S7-cine-t2, 1080x1920): the model put pink/magenta light dots on Grandpa's cheek (rule: no coloured light
asked of the video model). Per frame, inside a fixed face box right of the panel (x 690-900, y 585-765; the panel's pink
flowers stay at x < 650 all clip), magenta pixels get the hue and saturation of the surrounding skin, feathered.
  ~/.local/share/rea-video/.venv/bin/python3 .../patch/s7_cheek_fix.py
"""
import subprocess
from pathlib import Path
import cv2, numpy as np

ROOT = Path(__file__).resolve().parents[6]
CL = ROOT / "products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K09/gatec/plenx-build/clips"
SRC, DST = CL / "CLIP-S7-cine-t2.mp4", CL / "CLIP-S7-cine-t2-fix.mp4"
W, H, FPS = 1080, 1920, 24
X0, X1, Y0, Y1 = 690, 900, 585, 765


def fix(f):
    roi = f[Y0:Y1, X0:X1]
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV).astype(np.float32)
    hh, ss, vv = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    mag = ((hh > 130) & (hh < 175) & (ss > 40) & (vv > 90)).astype(np.uint8)
    skin = (hh < 25) & (ss > 40) & (vv > 90) & (mag == 0)
    if mag.sum() == 0 or skin.sum() < 50:
        return f
    m = cv2.GaussianBlur(cv2.dilate(mag * 255, np.ones((7, 7), np.uint8)), (0, 0), 3).astype(np.float32) / 255
    new = hsv.copy()
    new[..., 0] = np.median(hh[skin])
    new[..., 1] = np.minimum(ss, np.median(ss[skin]) * 1.1)
    new[..., 2] = np.minimum(vv, np.percentile(vv[skin], 90))
    out = cv2.cvtColor(new.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    g = f.copy()
    g[Y0:Y1, X0:X1] = (roi * (1 - m[..., None]) + out * m[..., None]).astype(np.uint8)
    return g


dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(SRC), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", str(DST)], stdin=subprocess.PIPE)
n = 0
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    enc.stdin.write(fix(np.frombuffer(buf, np.uint8).reshape(H, W, 3)).tobytes())
    n += 1
enc.stdin.close(); enc.wait(); dec.wait()
print("wrote", DST, n, "frames")
