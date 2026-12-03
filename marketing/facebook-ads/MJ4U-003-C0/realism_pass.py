#!/usr/bin/env python3
"""Realism pass for AI-generated clips (free, local; ffmpeg + OpenCV).

Rules and limits: research/reference/cinematography-for-ai-ads-2026-12.md, section 1.8 "Realism pass".

Order (fixed, mirrors a real camera then the lab):
  1 conform   24 fps, 1080x1920 (lanczos)
  2 shake     per shot, handheld-style shots only (smooth, sub-pixel, 0.4-1.6 Hz)
  3 shutter   motion blur by blending the previous frame (about a 180-degree shutter look)
  4 lens      halation on highlights, radial chromatic aberration (zero at centre), vignette
  5 grade     lift blacks, roll off highlights, slight desaturation
  6 grain     luma grain, fresh every frame, last
  7 encode    H.264 High, CRF 16, yuv420p, faststart

Run with the rea-video venv (has cv2 + numpy):
  ~/.local/share/rea-video/.venv/bin/python realism_pass.py IN.mp4 OUT.mp4 [--shake] [--strength 1.0]
      [--start 0] [--duration 4.5] [--no-halation] [--no-ca]

--strength scales every effect together (0.5 = half). Hard ceiling 1.5; above that it looks like a filter.
Use --shake only on shots written as handheld. Never on locked shots, product close-ups or the names close-up.
"""
import argparse
import subprocess
import sys

import cv2
import numpy as np

W, H, FPS = 1080, 1920, 24

# Defaults at strength 1.0, with the never-exceed value in the comment.
SHAKE_PX = 3.0          # peak translation in px at 1080 wide (never exceed 10 px, about 1% of width)
SHAKE_ROT_DEG = 0.12    # peak roll (never exceed 0.4 deg)
SHAKE_ZOOM = 1.012      # overscan to hide edges (keep >= 1 + 2*SHAKE_PX/W)
BLUR_PREV = 0.22        # weight of previous frame (never exceed 0.5 = full 360-degree smear)
HAL_THRESH = 0.80       # luma above this glows (never go below 0.70)
HAL_SIGMA = 18.0        # glow radius px
HAL_GAIN = 0.10         # glow amount, red-weighted (never exceed 0.25)
CA_SCALE = 0.0012       # R/B radial scale offset; ~1.1 px at the frame corner (never exceed 0.003)
VIG = 0.18              # corner darkening (never exceed 0.35)
LIFT = 0.025            # black lift (never exceed 0.06)
ROLLOFF = 0.88          # highlights compress above this point (never below 0.75)
DESAT = 0.07            # saturation cut (never exceed 0.20)
GRAIN = 0.016           # grain std dev on 0-1 luma (never exceed 0.04 for Meta feed)
GRAIN_SIZE = 0.7        # grain blur sigma px (0.5-1.0 survives re-encode; never above 1.2)


def read_frames(path, start, duration):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(start), "-i", path]
    if duration:
        cmd += ["-t", str(duration)]
    cmd += ["-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    n = len(raw) // (W * H * 3)
    return np.frombuffer(raw, np.uint8)[: n * W * H * 3].reshape(n, H, W, 3)


def smooth_noise(n, seed, freqs=(0.43, 0.71, 1.13, 1.59)):
    """Sum of sines at uneven frequencies (Hz) with random phase: smooth, non-repeating, -1..1."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / FPS
    amps = np.array([1.0, 0.6, 0.35, 0.2])
    s = sum(a * np.sin(2 * np.pi * f * t + rng.uniform(0, 2 * np.pi)) for a, f in zip(amps, freqs))
    return s / amps.sum()


def radial_scale(ch, k):
    m = cv2.getRotationMatrix2D((W / 2, H / 2), 0, 1 + k)
    return cv2.warpAffine(ch, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--shake", action="store_true", help="handheld-style shots only")
    ap.add_argument("--strength", type=float, default=1.0)
    ap.add_argument("--start", type=float, default=0.0)
    ap.add_argument("--duration", type=float, default=0.0)
    ap.add_argument("--no-halation", action="store_true")
    ap.add_argument("--no-ca", action="store_true")
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    s = min(max(a.strength, 0.0), 1.5)

    frames = read_frames(a.inp, a.start, a.duration)
    n = len(frames)
    if n == 0:
        sys.exit("no frames read")

    # Precomputed maps
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / np.sqrt(2)
    vignette = (1 - VIG * s * np.clip(r, 0, 1) ** 2.2)[..., None]
    sx, sy = smooth_noise(n, a.seed), smooth_noise(n, a.seed + 1)
    sr = smooth_noise(n, a.seed + 2, freqs=(0.37, 0.83, 1.21, 1.7))
    rng = np.random.default_rng(a.seed + 3)

    enc = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "16",
         "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.out],
        stdin=subprocess.PIPE)

    prev = None
    for i in range(n):
        f = frames[i].astype(np.float32) / 255.0

        # 2 shake (sub-pixel affine, slight overscan so edges never show)
        if a.shake and s > 0:
            m = cv2.getRotationMatrix2D((W / 2, H / 2), SHAKE_ROT_DEG * s * sr[i], SHAKE_ZOOM)
            m[0, 2] += SHAKE_PX * s * sx[i]
            m[1, 2] += SHAKE_PX * s * sy[i]
            f = cv2.warpAffine(f, m, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

        # 3 shutter: blend with previous frame (only moving pixels change)
        cur = f
        if prev is not None:
            w = BLUR_PREV * s
            f = (1 - w) * cur + w * prev
        prev = cur

        # 4a halation: blur bright parts, add back warm
        if not a.no_halation:
            luma = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
            mask = np.clip((luma - HAL_THRESH) / (1 - HAL_THRESH), 0, 1)
            glow = cv2.GaussianBlur(f * mask[..., None], (0, 0), HAL_SIGMA)
            f = f + HAL_GAIN * s * glow * np.array([0.55, 0.8, 1.0], np.float32)  # BGR, red-weighted

        # 4b chromatic aberration: radial, zero at the centre, grows to corners
        if not a.no_ca:
            b, g, rr = cv2.split(f)
            f = cv2.merge([radial_scale(b, -CA_SCALE * s), g, radial_scale(rr, CA_SCALE * s)])

        # 4c vignette
        f = f * vignette
        f = f.astype(np.float32)

        # 5 grade: lift, highlight roll-off, desaturate
        f = LIFT * s + f * (1 - LIFT * s)
        k = ROLLOFF + (1 - ROLLOFF) * (1 - s) if s < 1 else ROLLOFF
        over = np.clip(f - k, 0, None)
        f = np.where(f > k, k + (1 - k) * (1 - np.exp(-over / (1 - k))), f)
        gray = cv2.cvtColor(np.clip(f, 0, 1), cv2.COLOR_BGR2GRAY)[..., None]
        f = gray + (f - gray) * (1 - DESAT * s)

        # 6 grain: luma only, fresh per frame, softer in deep shadow and clipped highlights
        if s > 0:
            g = rng.standard_normal((H, W)).astype(np.float32)
            g = cv2.GaussianBlur(g, (0, 0), GRAIN_SIZE)
            g /= g.std() + 1e-6
            lum = cv2.cvtColor(np.clip(f, 0, 1), cv2.COLOR_BGR2GRAY)
            weight = 0.5 + 2.0 * lum * (1 - lum)  # peaks in mid-tones
            f = f + (GRAIN * s * g * weight)[..., None]

        enc.stdin.write((np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())

    enc.stdin.close()
    enc.wait()
    print(f"wrote {a.out}: {n} frames, shake={'on' if a.shake else 'off'}, strength={s}")


if __name__ == "__main__":
    main()
