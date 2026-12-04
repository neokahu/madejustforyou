#!/usr/bin/env python3
"""K21 A1/A2: lay the approved live window layer (C2, sad, watching the porch) over a new locked plate clip.

Owner rule (2026-12-02/03): the neighbour in the window must clearly be C2, alive, sad, not waving, blurred like the
house. Method (PLENX-BATCH-STATUS.md): the window area was animated alone at full size (window-anim/CLIP-WIN-<A>-sad.mp4,
made from a 180x320 crop of the old plate at REGION); here it is scaled back, registered to the new plate, colour-matched
to the new light on the siding ring around the opening, blurred and composited through the feathered mask-<A>.png.

  PY=~/.local/share/rea-video/.venv/bin/python3
  $PY window_composite.py A1 <plate.mp4> <old_ref_frame.png> <out.mp4> [--blur 2.5] [--scales 0.8:1.25] [--debug dir]

Registration: the old plate's 180x320 crop (with a 60 px context pad) is matched multi-scale into the new plate's
frame 0, then the window's position is tracked per frame (+-24 px) so a small model drift does not shear the patch.
"""
import argparse, subprocess, sys
from pathlib import Path
import cv2, numpy as np

ROOT = Path(__file__).resolve().parents[6]
WA = ROOT / "products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K21/gatec/plenx-build/window-anim"
REGION = {"A1": (577, 675, 180, 320), "A2": (518, 560, 180, 320)}
PAD = 60


def read_frames(path):
    cap = cv2.VideoCapture(str(path)); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        fr.append(f)
    fps = cap.get(cv2.CAP_PROP_FPS); cap.release()
    return fr, fps


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shot"); ap.add_argument("plate"); ap.add_argument("oldref"); ap.add_argument("out")
    ap.add_argument("--blur", type=float, default=2.5); ap.add_argument("--scales", default="0.8:1.25")
    ap.add_argument("--debug")
    a = ap.parse_args()
    x0, y0, w, h = REGION[a.shot]
    plate, fps = read_frames(a.plate)
    H, W = plate[0].shape[:2]
    assert (W, H) == (1080, 1920), (W, H)
    old = cv2.resize(cv2.imread(a.oldref), (1080, 1920), interpolation=cv2.INTER_AREA)
    ctx = old[y0 - PAD:y0 + h + PAD, x0 - PAD:x0 + w + PAD]
    g0 = cv2.cvtColor(plate[0], cv2.COLOR_BGR2GRAY)
    best = None
    s_lo, s_hi = map(float, a.scales.split(":"))
    for s in np.linspace(s_lo, s_hi, 46):
        t = cv2.cvtColor(cv2.resize(ctx, None, fx=s, fy=s, interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        if t.shape[0] >= H or t.shape[1] >= W: continue
        r = cv2.matchTemplate(g0, t, cv2.TM_CCOEFF_NORMED)
        _, mv, _, ml = cv2.minMaxLoc(r)
        if best is None or mv > best[0]:
            best = (mv, s, ml)
    score, s, (mx, my) = best
    wx, wy = mx + PAD * s, my + PAD * s          # window crop top-left in the new plate
    ww, wh = w * s, h * s
    print(f"{a.shot}: match score {score:.3f} scale {s:.3f} at ({wx:.1f},{wy:.1f}) size {ww:.1f}x{wh:.1f}")
    # per-frame tracking of the window area (context box): position AND scale (the model may drift the camera a little)
    tb = (int(round(wx - 30)), int(round(wy - 30)), int(round(ww + 60)), int(round(wh + 60)))
    tmpl0 = cv2.cvtColor(plate[0][tb[1]:tb[1] + tb[3], tb[0]:tb[0] + tb[2]], cv2.COLOR_BGR2GRAY)
    cx0, cy0 = tb[0] + tb[2] / 2, tb[1] + tb[3] / 2
    R = 90
    track = []
    for f in plate:
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        best_f = None
        for sc in np.arange(0.94, 1.20, 0.01):
            t = cv2.resize(tmpl0, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
            th, tw = t.shape
            sx0, sy0 = int(max(cx0 - tw / 2 - R, 0)), int(max(cy0 - th / 2 - R, 0))
            sub = g[sy0:int(min(cy0 + th / 2 + R, H)), sx0:int(min(cx0 + tw / 2 + R, W))]
            if sub.shape[0] < th or sub.shape[1] < tw: continue
            r = cv2.matchTemplate(sub, t, cv2.TM_CCOEFF_NORMED)
            _, mv, _, ml = cv2.minMaxLoc(r)
            if best_f is None or mv > best_f[0]:
                best_f = (mv, sc, sx0 + ml[0] + tw / 2, sy0 + ml[1] + th / 2)
        track.append(best_f[1:])
    track = np.array(track, np.float32)
    k = 7
    sm = np.stack([np.convolve(np.pad(track[:, i], (k // 2, k // 2), mode="edge"), np.ones(k) / k, mode="valid") for i in range(3)], 1)
    print(f"{a.shot}: track scale {sm[:,0].min():.3f}..{sm[:,0].max():.3f}  cx {sm[:,1].min()-cx0:.1f}..{sm[:,1].max()-cx0:.1f}  cy {sm[:,2].min()-cy0:.1f}..{sm[:,2].max()-cy0:.1f}")
    win, _ = read_frames(WA / f"CLIP-WIN-{a.shot}-sad.mp4")
    mask = cv2.imread(str(WA / f"mask-{a.shot}.png"), cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255.0
    # colour match: siding/frame ring just outside the opening, WIN frame 0 vs new plate frame 0
    def place(img, dx, dy, interp=cv2.INTER_AREA, sc=1.0, cx=None, cy=None):
        cx = cx0 if cx is None else cx; cy = cy0 if cy is None else cy
        # window box relative to the tracked context centre, scaled by sc
        bx, by = cx + (wx - cx0) * sc, cy + (wy - cy0) * sc
        M = np.float32([[ww * sc / img.shape[1], 0, bx + dx], [0, wh * sc / img.shape[0], by + dy]])
        return cv2.warpAffine(img, M, (W, H), flags=interp, borderMode=cv2.BORDER_CONSTANT)
    mfull = place(mask, 0, 0, cv2.INTER_LINEAR)
    ring = (cv2.dilate((mfull > 0.02).astype(np.uint8), np.ones((25, 25), np.uint8)) > 0) & (mfull <= 0.02)
    boxm = place(np.ones((h, w), np.float32), 0, 0, cv2.INTER_NEAREST) > 0.5
    ring &= boxm
    w0 = place(cv2.resize(win[0], (w, h), interpolation=cv2.INTER_AREA), 0, 0)
    gain = []
    for c in range(3):
        a_ = w0[..., c][ring].astype(np.float32); b_ = plate[0][..., c][ring].astype(np.float32)
        gain.append((b_.std() / max(a_.std(), 1e-3), b_.mean(), a_.mean()))
    print(f"{a.shot}: colour gain", [(round(g, 2), round(m1 - m0, 1)) for g, m1, m0 in gain])
    out = []
    n = len(plate)
    for i, f in enumerate(plate):
        wf = cv2.resize(win[min(i, len(win) - 1)], (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
        for c in range(3):
            g, m1, m0 = gain[c]
            g = float(np.clip(g, 0.8, 1.25))
            wf[..., c] = (wf[..., c] - m0) * g + m1
        wf = np.clip(wf, 0, 255)
        sc_, cx_, cy_ = sm[i]
        lay = place(wf, 0, 0, sc=sc_, cx=cx_, cy=cy_)
        if a.blur > 0:
            lay = cv2.GaussianBlur(lay, (0, 0), a.blur)
        al = place(mask, 0, 0, cv2.INTER_LINEAR, sc=sc_, cx=cx_, cy=cy_)[..., None]
        comp = f.astype(np.float32) * (1 - al) + lay.astype(np.float32) * al
        out.append(np.clip(comp, 0, 255).astype(np.uint8))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", f"{fps}",
                          "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "slow", "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
    for f in out: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    if a.debug:
        d = Path(a.debug); d.mkdir(parents=True, exist_ok=True)
        for i in (0, n // 2, n - 1):
            bx = (int(wx) - 120, int(wy) - 120, int(ww) + 240, int(wh) + 240)
            crop = out[i][bx[1]:bx[1] + bx[3], bx[0]:bx[0] + bx[2]]
            cv2.imwrite(str(d / f"{a.shot}-win-f{i}.png"), cv2.resize(crop, None, fx=2, fy=2))
    print("wrote", a.out, n, "frames")


if __name__ == "__main__":
    main()
