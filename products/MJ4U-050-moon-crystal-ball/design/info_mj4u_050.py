# Listing images 10 "What Makes It Special" and 11 "See the Size at a Glance" for MJ4U-050, MJ4U style
# (same palette/fonts/cards as pd_mj4u_050.py, which is imported for its helpers and true-scale product()).
# Size facts: ball 3.2 in (8 cm) / 4 in (10 cm); baseball ~2.9 in, softball ~3.8 in (regulation sizes).
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pd_mj4u_050 as pd
from pd_mj4u_050 import font, ctext, circle, card, CREAM, INK, STONE, CLAY, H
A = H + '../build/anh/'

def header(d, title, sub, label=None):
    ctext(d, 95, title, font('pf.ttf', 124, 700), INK)
    ctext(d, 255, sub, font('hk.ttf', 46, 500), STONE)
    d.line([(890, 338), (1110, 338)], fill=CLAY, width=4)
    if label: ctext(d, 378, label, font('hk.ttf', 40, 700), CLAY, track=3)

def rounded(img, w, h, r=28):
    s = max(w / img.width, h / img.height); im = img.resize((int(img.width * s + .5), int(img.height * s + .5)), Image.LANCZOS)
    l = (im.width - w) // 2; t = (im.height - h) // 2; im = im.crop((l, t, l + w, t + h)).convert('RGBA')
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255); im.putalpha(m); return im

# ---------- 11: size at a glance ----------
B = Image.open(H + 'balls_ref.png').convert('RGB'); b = np.asarray(B).astype(int)
bgc = np.median(b[:40].reshape(-1, 3), 0)
m = np.abs(b - bgc).sum(2) > 60; m = ndimage.binary_opening(m, iterations=3); lab, n = ndimage.label(m)
sz = ndimage.sum(m, lab, range(1, n + 1)); big = sorted(range(1, n + 1), key=lambda i: -sz[i - 1])[:2]
balls = []
for i in big:
    ys, xs = np.nonzero(lab == i)
    x0, x1 = xs.min(), xs.max(); dpx = x1 - x0; cx = (x0 + x1) / 2
    yc = ys[(xs > cx - 3) & (xs < cx + 3)]; cy = yc.max() - dpx / 2  # bottom of the ball is crisp, top highlight melts into the backdrop
    crop = B.crop((int(cx - dpx / 2 - 2), int(cy - dpx / 2 - 2), int(cx + dpx / 2 + 2), int(cy + dpx / 2 + 2))).convert('RGBA')
    mk = Image.new('L', crop.size, 0); ImageDraw.Draw(mk).ellipse([2, 2, crop.width - 3, crop.height - 3], fill=255); crop.putalpha(mk.filter(ImageFilter.GaussianBlur(1.2)))
    balls.append((cx, crop))
balls.sort(key=lambda t: t[0]); baseball, softball = balls[0][1], balls[1][1]

S = 100  # px per inch, shared by everything in the panel
c = Image.new('RGBA', (2000, 2000), CREAM + (255,)); d = ImageDraw.Draw(c)
header(d, "See the Size at a Glance", "Shown to scale, next to balls you already know", "TRUE TO SCALE")
px0, py0, px1, py1 = 140, 460, 1860, 1330
mask = Image.new('L', c.size, 0); ImageDraw.Draw(mask).rounded_rectangle([px0, py0, px1, py1], 28, fill=255)
panel = Image.new('RGBA', c.size, (14, 12, 10, 255)); floor = py1 - 150
k = 3.2 * S / (pd.D * pd.F8)
labels = []
for scale, pcx, ball, bin_, bname, gin in [(pd.F8, 370, baseball, 2.9, "Baseball", "3.2 in"), (pd.F8 * 1.25, 1200, softball, 3.8, "Softball", "4 in")]:
    im, ox, oy = pd.product(scale)
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    x = int(pcx - (ox + pd.bcx) * k); y = int(floor - (oy + pd.ybase_bot) * k)
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([pcx - 230, floor - 20, pcx + 230, floor + 24], fill=(255, 190, 120, 70))
    panel.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22))); panel.alpha_composite(im, (x, y))
    bd = int(bin_ * S); bb = ball.resize((bd, bd), Image.LANCZOS)
    bx = int(pcx + scale / pd.F8 * 3.2 * S / 2 + 40 + bd / 2)
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([bx - bd * .45, floor - 14, bx + bd * .45, floor + 16], fill=(0, 0, 0, 150))
    panel.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); panel.alpha_composite(bb, (int(bx - bd / 2), floor - bd + 4))
    labels.append((pcx, f"{gin} ball", bx, f"{bname} ~{bin_} in"))
c.paste(panel, (0, 0), mask); d = ImageDraw.Draw(c)
for pcx, l1, bx, l2 in labels:
    for x, t, col in [(pcx, l1, (255, 248, 236)), (bx, l2, (205, 195, 180))]:
        ft = font('hk.ttf', 44 if col[0] == 255 else 38, 700 if col[0] == 255 else 500)
        d.text((x - d.textlength(t, font=ft) / 2, floor + 58), t, font=ft, fill=col)
d.line([(935, py0 + 60), (935, py1 - 60)], fill=(60, 54, 48), width=2)
rows = [("3.2 in (8 cm)", "About a baseball. Fits a nightstand or desk."),
        ("4 in (10 cm)", "About a softball. A bigger moon and bigger names.")]
y = 1405
for t, s in rows:
    x0 = 230; d.ellipse([x0, y + 14, x0 + 22, y + 36], fill=CLAY)
    d.text((x0 + 50, y), t, font=font('hk.ttf', 46, 700), fill=INK)
    d.text((x0 + 50 + d.textlength(t, font=font('hk.ttf', 46, 700)) + 30, y + 4), s, font=font('hk.ttf', 40, 400), fill=STONE)
    y += 92
ctext(d, 1640, "Both sizes sit on the same wooden LED base, 2.75 in (7 cm) wide.", font('hk.ttf', 36, 400), STONE)
ctext(d, 1880, "Pick the size that fits your space.", font('pf.ttf', 48, 600), CLAY)
c.convert('RGB').save(A + '11_size.png'); print('wrote 11_size.png')

# ---------- 10: what makes it special ----------
c = Image.new('RGBA', (2000, 2000), CREAM + (255,)); d = ImageDraw.Draw(c)
header(d, "What Makes It Special", "Personalized Our Moon Crystal Ball Night Light")
hero = rounded(Image.open(A + '05.png').convert('RGB').crop((0, 250, 1200, 878)), 1720, 900)
sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([140, 416, 1860, 1316], 28, fill=(0, 0, 0, 30)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
c.alpha_composite(hero, (140, 410))
pr = Image.open(A + 'p_married.png').convert('RGBA'); dk = Image.new('RGBA', pr.size, (14, 12, 10, 255)); dk.alpha_composite(pr); pr = dk.convert('RGB')
s04 = Image.open(A + '04.png').convert('RGB'); W4 = s04.width
q = lambda f, b: Image.open(A + f).convert('RGB').crop(b)
items = [(q('04.png', (440, 385, 740, 685)), "The real moon of your night", "Pick a date and see the moon\nexactly as it was"),
         (q('04.png', (325, 410, 625, 710)), "Your names and words", "Two names, the date, a quote\nand an optional family line"),
         (q('04.png', (360, 800, 860, 1100)), "A warm glow at night", "Soft warm-white LED,\nUSB powered"),
         (q('03.png', (230, 280, 830, 880)), "A gift made to keep", "Laser engraved inside the glass,\nit will not fade")]
cw, ch = 845, 230; gx = 30
for i, (im, t, s) in enumerate(items):
    x = 140 + (i % 2) * (cw + gx); y = 1360 + (i // 2) * (ch + 24)
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x, y + 6, x + cw, y + ch + 6], 28, fill=(0, 0, 0, 18)); c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(c); d.rounded_rectangle([x, y, x + cw, y + ch], 28, fill=(255, 255, 255), outline=(236, 229, 216), width=3)
    ci = circle(im, 170); c.alpha_composite(ci, (x + 30, y + (ch - ci.height) // 2))
    d.text((x + 236, y + 40), t, font=font('hk.ttf', 42, 700), fill=INK)
    for j, ln in enumerate(s.split('\n')): d.text((x + 236, y + 104 + j * 40), ln, font=font('hk.ttf', 33, 400), fill=STONE)
ctext(d, 1880, "A gift for the night your story began.", font('pf.ttf', 48, 600), CLAY)
c.convert('RGB').save(A + '10_special.png'); print('wrote 10_special.png')
