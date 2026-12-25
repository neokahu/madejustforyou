"""PhotoFigure Facebook page cover, 1640x624 (Meta: shows 820x312 on desktop, ~640x360 centre on mobile, so all
text and figures sit inside the centre 1200x460 safe area). Brand colours, logo and fonts from brand/README.md; the
figures are the real cutouts made for the ads (never generated here).
  /usr/local/bin/python3 make_cover.py   -> photofigure-fb-cover.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ADS = os.path.join(HERE, "..")
CREAM, SAND, DARK, RED = (250, 247, 240), (244, 238, 224), (30, 37, 37), (190, 12, 29)
W, H = 1640, 624


def font(name, size, wght):
    f = ImageFont.truetype(os.path.join(HERE, "fonts", name), size)
    try:
        f.set_variation_by_axes([wght] if name == "Lora.ttf" else [14, wght])
    except Exception:
        pass
    return f


def fig(path, h):
    im = Image.open(path).convert("RGBA")
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


im = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(im)
d.rectangle([0, H - 150, W, H], fill=SAND)                      # soft tabletop band
left = fig(os.path.join(ADS, "turnaround", "man-dog-bench", "cutouts", "01-front.png"), 360)
right = fig(os.path.join(ADS, "ads", "PFN-TT-V2V", "refs", "FIG-CARIC-cutout.png"), 360)
base_y = H - 95
for f, cx in ((left, 330), (right, 1310)):
    d.ellipse([cx - f.width * 0.42, base_y - 18, cx + f.width * 0.42, base_y + 22], fill=(232, 224, 206))
    im.paste(f, (round(cx - f.width / 2), base_y - f.height), f)
lg = Image.open(os.path.join(HERE, "photofigure-logo.png")).convert("RGBA")
lg = lg.resize((420, round(lg.height * 420 / lg.width)), Image.LANCZOS)
solid = Image.new("RGBA", lg.size, DARK + (255,)); solid.putalpha(lg.getchannel("A"))
im.paste(solid, ((W - lg.width) // 2, 150), solid)
t = "Your photo, turned into them."
f1 = font("Lora.ttf", 42, 600)
d.text(((W - d.textlength(t, font=f1)) / 2, 150 + lg.height + 20), t, font=f1, fill=DARK)
t2 = "Hand-painted figurines from one photo"
f2 = font("Inter.ttf", 26, 500)
d.text(((W - d.textlength(t2, font=f2)) / 2, 150 + lg.height + 86), t2, font=f2, fill=RED)
im.save(os.path.join(HERE, "photofigure-fb-cover.png"))
print("saved photofigure-fb-cover.png")
