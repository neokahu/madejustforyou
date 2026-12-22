import subprocess, sys, tempfile, os
from PIL import Image, ImageDraw
# clipsheet.py clip.mp4 out.jpg [step]  -> one frame per step seconds, labelled
clip, out = sys.argv[1], sys.argv[2]; step = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
t = tempfile.mkdtemp()
subprocess.run(["ffmpeg", "-v", "error", "-i", clip, "-vf", f"fps={1/step},scale=300:-1", f"{t}/f%03d.png"], check=True)
fr = sorted(os.listdir(t)); ims = [Image.open(f"{t}/{f}") for f in fr]; w, h = ims[0].size; cols = 5
s = Image.new("RGB", (cols * w, -(-len(ims) // cols) * (h + 20)), "white"); d = ImageDraw.Draw(s)
for k, im in enumerate(ims):
    x, y = (k % cols) * w, (k // cols) * (h + 20); s.paste(im, (x, y + 20)); d.text((x + 4, y + 4), f"{k*step:.1f}s", fill="black")
s.save(out, quality=85)
