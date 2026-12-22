#!/usr/local/bin/python3
"""QA sheet for one clip: a frame every 0.5 s (labelled) + optional dome strip (crop box as fractions x0,y0,x1,y1).
  qa_clip.py <clip.mp4> <out-prefix> [x0,y0,x1,y1]"""
import subprocess, sys, os, tempfile, glob
from PIL import Image, ImageDraw, ImageFont
clip, pre = sys.argv[1], sys.argv[2]
box = [float(v) for v in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
d = tempfile.mkdtemp()
subprocess.run(["ffmpeg", "-loglevel", "error", "-i", clip, "-vf", "fps=2", f"{d}/f%03d.png"], check=True)
fs = sorted(glob.glob(f"{d}/f*.png"))
f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 22)
def sheet(ims, out, cols):
    w, h = ims[0].size; rows = (len(ims) + cols - 1) // cols
    S = Image.new("RGB", (cols * w, rows * h), "white"); dr = ImageDraw.Draw(S)
    for i, im in enumerate(ims):
        x, y = (i % cols) * w, (i // cols) * h; S.paste(im, (x, y))
        dr.rectangle((x, y, x + 80, y + 30), fill="black"); dr.text((x + 6, y + 4), f"{i*0.5:.1f}s", fill="yellow", font=f)
    S.save(out, quality=85)
full = [Image.open(p).convert("RGB").resize((360, 640)) for p in fs]
sheet(full, pre + "-sheet.jpg", 5)
if box:
    crops = []
    for p in fs:
        im = Image.open(p).convert("RGB"); W, H = im.size
        c = im.crop((int(box[0]*W), int(box[1]*H), int(box[2]*W), int(box[3]*H)))
        crops.append(c.resize((300, int(300 * c.height / c.width))))
    sheet(crops, pre + "-dome-strip.jpg", 9)
print(pre, len(fs), "frames")
