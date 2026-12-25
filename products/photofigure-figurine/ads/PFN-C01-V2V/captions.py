"""Burn the caption cards into the C01 cut (B1, B2, B3-r1, B5-r1, smooth joins).
Cards follow the caption rules: <= 8 words, >= 0.5 + 0.33 s per word, one therefore/but chain, each card over the
shot it describes, placed per card in the band clear of her face and the figure (see CARDS).
  /usr/local/bin/python3 captions.py
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "cuts", "C2-B1-B2-B3r1-B5r1-smooth.mp4")
OUT = os.path.join(HERE, "cuts", "C2-B1-B2-B3r1-B5r1-captions.mp4")
# start, end (s), text, y centre. Each y is the band where this shot has neither her face nor the figure
# (mapped frame by frame): below the box; across the cardigan between face and figure; between her raised arm and
# the figure; below the held figure. All inside the 4:5 Feed crop (y 285-1635) as far as the shot allows.
CARDS = [
    (0.3, 4.6, "Grandma opened one small gift from the family.", 1565),   # unboxing (B1)
    (4.9, 8.7, "Inside, from one old photo: Grandpa and Max.", 845),    # therefore: she looks at the figure (B2)
    (9.0, 13.1, "But she hadn't seen them together in years.", 1035),  # but: hand to her mouth (B3-r1)
    (13.5, 19.4, "So she held them close and couldn't speak.", 1565),  # therefore: holds it, hand over mouth (B5-r1)
]
W, H = 1080, 1920
FONT = ImageFont.truetype("/System/Library/Fonts/Avenir Next.ttc", 54, index=2)  # Avenir Next Demi Bold


def wrap(text, draw, max_w=860):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=FONT) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


if __name__ == "__main__":
    inputs, chains = [], []
    for i, (a, b, text, y_center) in enumerate(CARDS):
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        lines = wrap(text, d)
        lh = 68
        box_h = lh * len(lines) + 36
        box_w = max(d.textlength(l, font=FONT) for l in lines) + 70
        x0, y0 = (W - box_w) / 2, y_center - box_h / 2
        d.rounded_rectangle([x0, y0, x0 + box_w, y0 + box_h], radius=26, fill=(0, 0, 0, 150))
        for k, l in enumerate(lines):
            tw = d.textlength(l, font=FONT)
            d.text(((W - tw) / 2, y0 + 16 + k * lh), l, font=FONT, fill=(255, 255, 255, 255))
        p = os.path.join(HERE, "cuts", "_card%d.png" % i)
        img.save(p)
        inputs += ["-i", p]
    for i, (a, b, _, _y) in enumerate(CARDS):
        prev = "[0:v]" if i == 0 else "[o%d]" % (i - 1)
        fade = "[%d:v]format=rgba,fade=in:st=%.2f:d=0.25:alpha=1,fade=out:st=%.2f:d=0.25:alpha=1[c%d]" % (i + 1, a, b - 0.25, i)
        chains.append(fade)
        chains.append("%s[c%d]overlay=0:0:enable='between(t,%.2f,%.2f)'[o%d]" % (prev, i, a, b, i))
    fc = ";".join(chains)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", SRC]
    for i in range(len(CARDS)):
        cmd += ["-loop", "1", "-t", "22", "-i", os.path.join(HERE, "cuts", "_card%d.png" % i)]
    cmd += ["-filter_complex", fc, "-map", "[o%d]" % (len(CARDS) - 1), "-map", "0:a", "-c:v", "libx264", "-crf", "18",
            "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", OUT]
    subprocess.run(cmd, check=True)
    for i in range(len(CARDS)):
        os.remove(os.path.join(HERE, "cuts", "_card%d.png" % i))
    for a, b, t, _y in CARDS:
        n = len(t.split())
        print("%5.1f-%5.1f  %d words  %.1f s (min %.1f)  %s" % (a, b, n, b - a, 0.5 + 0.33 * n, t))
    print("saved", OUT)
