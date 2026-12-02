#!/usr/bin/env python3
"""contact sheet: a frame every 1.5 s (0.0 ... 33.0) plus the last frame, timestamped. Index only."""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[5]
CUTS = ROOT / "products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K11/gatec/cuts"
FPS, NFR, tw, th = 24, 840, 216, 384
for arm in sys.argv[1:] or ["A", "B"]:
    path = CUTS / f"K11-{arm}-plenx-35s.mp4"
    picks = [round(i * 1.5 * FPS) for i in range(int(34.0 / 1.5) + 1)] + [NFR - 1]
    sel = "+".join(f"eq(n\\,{n})" for n in picks)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"select={sel},scale={tw}:{th}", "-fps_mode", "passthrough",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 16)
    cols = 8; rows = -(-len(picks) // cols)
    sheet = Image.new("RGB", (cols * tw, rows * (th + 24)), (15, 15, 15))
    for i, n in enumerate(picks):
        im = Image.frombuffer("RGB", (tw, th), p.stdout.read(tw * th * 3), "raw", "RGB", 0, 1).copy()
        x, y = (i % cols) * tw, (i // cols) * (th + 24)
        sheet.paste(im, (x, y)); ImageDraw.Draw(sheet).text((x + 4, y + th + 3), f"{n / FPS:.2f}s f{n}", font=f, fill=(255, 230, 120))
    p.wait()
    out = CUTS / f"K11-{arm}-plenx-35s_contact.jpg"; sheet.save(out, quality=85); print("wrote", out)
