#!/usr/local/bin/python3
"""Key-frame method step 3: a labelled contact sheet of the source every 0.5 s, to read the person's motion from.

  python3 ~/.claude/skills/keyframe-swap/scripts/motion_sheet.py <video> <start s> <end s> <out.jpg> [--step 0.5]

Read it frame by frame and write what the person does at each time into the shot/test "motion_read"
([{"t": 24.0, "does": "..."}, ...]); the clip prompt follows it beat by beat. Owner 2026-12-24: the prompt written
from this read was "good. Much better" than a generic motion line. Free.
"""
import io, subprocess, sys

from PIL import Image, ImageDraw


def main():
    a = sys.argv[1:]
    if len(a) < 4:
        sys.exit(__doc__)
    video, t0, t1, out = a[0], float(a[1]), float(a[2]), a[3]
    step = float(a[a.index("--step") + 1]) if "--step" in a else 0.5
    ts, t = [], t0
    while t <= t1 + 1e-6:
        ts.append(round(t, 2)); t += step
    W, H, cols = 216, 384, 7
    sheet = Image.new("RGB", (cols * W, ((len(ts) + cols - 1) // cols) * H), "black")
    for i, t in enumerate(ts):
        png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", video, "-frames:v", "1", "-vf",
                              f"scale={W}:{H}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        if not png:
            continue
        im = Image.open(io.BytesIO(png)).convert("RGB")
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 62, 16], fill="black"); d.text((4, 3), f"{t:.1f}s", fill="yellow")
        sheet.paste(im, ((i % cols) * W, (i // cols) * H))
    sheet.save(out, quality=85)
    print(f"{len(ts)} frames -> {out}")


if __name__ == "__main__":
    main()
