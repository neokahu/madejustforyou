# Product Details MJ4U-050 (Our Moon crystal ball) in the MJ4U style, visual skill 16.0:
# Cream, Playfair 700 + Hanken, Clay rulers, white cards radius 28. 2000x2000.
# Facts (Printway CBNL product page + mockup TIF base diagram, 00_cong0/product_base.md):
#   ball 3.15 in (8 cm) / 3.94 in (10 cm), K5 crystal, laser engraved inside;
#   base for 8 and 10 cm balls: 7 cm (2.75 in) wide, 2 cm (0.79 in) tall, warm-white LED, USB powered.
# Products are drawn at TRUE ratio: same base, ball scaled 8:10.
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage
H = os.path.dirname(os.path.abspath(__file__)) + '/'
F = H + 'fonts/'
CREAM = (251, 246, 238); INK = (46, 40, 34); STONE = (138, 126, 112); CLAY = (193, 95, 60)

def font(f, size, w):
    ft = ImageFont.truetype(F + f, size)
    ft.set_variation_by_axes([w])
    return ft

def ctext(d, y, s, ft, fill, W=2000, track=0, cx=None):
    cx = W / 2 if cx is None else cx
    if track:
        w = sum(d.textlength(c, font=ft) for c in s) + track * (len(s) - 1); x = cx - w / 2
        for c in s: d.text((x, y), c, font=ft, fill=fill); x += d.textlength(c, font=ft) + track
    else:
        d.text((cx - d.textlength(s, font=ft) / 2, y), s, font=ft, fill=fill)

def hdim(d, x0, x1, y, label, sz=44):
    ft = font('hk.ttf', sz, 700); tw = d.textlength(label, font=ft); cx = (x0 + x1) / 2
    d.line([(x0, y), (cx - tw / 2 - 24, y)], fill=CLAY, width=4); d.line([(cx + tw / 2 + 24, y), (x1, y)], fill=CLAY, width=4)
    for x in (x0, x1): d.line([(x, y - 16), (x, y + 16)], fill=CLAY, width=4)
    d.text((cx - tw / 2, y - sz * 0.62), label, font=ft, fill=INK)

def circle(img, size):
    s = size / min(img.size); im = img.resize((int(img.width * s + .5), int(img.height * s + .5)), Image.LANCZOS)
    l = (im.width - size) // 2; t = (im.height - size) // 2; im = im.crop((l, t, l + size, t + size)).convert('RGBA')
    m = Image.new('L', (size * 4,) * 2, 0); ImageDraw.Draw(m).ellipse([0, 0, size * 4 - 1, size * 4 - 1], fill=255)
    im.putalpha(m.resize((size, size), Image.LANCZOS))
    o = Image.new('RGBA', (size + 8,) * 2, (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse([0, 0, size + 7, size + 7], outline=CLAY, width=4)
    o.alpha_composite(im, (4, 4)); return o

def card(c, x, y, w, h, img, title, sub):
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([x, y + 6, x + w, y + h + 6], 28, fill=(0, 0, 0, 18))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(c); d.rounded_rectangle([x, y, x + w, y + h], 28, fill=(255, 255, 255), outline=(236, 229, 216), width=3)
    c.alpha_composite(img, (int(x + (w - img.width) / 2), int(y + 34)))
    t1 = font('hk.ttf', 42, 700); ty = y + 34 + img.height + 26
    d.text((x + (w - d.textlength(title, font=t1)) / 2, ty), title, font=t1, fill=INK)
    lines = sub.split('\n'); t2 = font('hk.ttf', 34 if len(lines) == 1 else 30, 400)
    for j, ln in enumerate(lines): d.text((x + (w - d.textlength(ln, font=t2)) / 2, ty + 58 + j * 38), ln, font=t2, fill=STONE)

# ---- product photo: our print engraved into the lit Printway ball (build/mockup_live), on black
P = Image.open(H + 'sp_engraved_on_black.png').convert('RGB')
g = np.asarray(P.convert('L')) > 22
g = ndimage.binary_opening(g, iterations=2); lab, n = ndimage.label(g); g = lab == (np.argmax(ndimage.sum(g, lab, range(1, n + 1))) + 1)
rows = np.nonzero(g.any(1))[0]; widths = g.sum(1)
ytop = rows[0]
# ball = widest row in the upper half; base top rim = first row below the ball where width grows again
up = range(ytop, ytop + int((rows[-1] - ytop) * 0.55)); yw = max(up, key=lambda r: widths[r]); D = widths[yw]
cols = np.nonzero(g[yw])[0]; bcx = (cols[0] + cols[-1]) / 2; bcy = ytop + D / 2
# base bottom: last row before the reflection (width collapses under the base)
below = [r for r in range(int(bcy + D / 2), rows[-1]) if widths[r] < 0.5 * widths[int(bcy + D / 2)]]
ybase_bot = below[0] if below else rows[-1]
print('ball D', D, 'centre', bcx, bcy, 'base bottom', ybase_bot)
# The photo's ball is narrower than its base (D / base = 0.95), but an 8 cm ball is 3.15 / 2.75 = 1.145 x the 7 cm base.
# F8 = ball scale that makes the 8 cm ball true to the base; the 10 cm ball is F8 * 1.25.
BW = widths[int(bcy + D / 2) + 40]
F8 = (3.15 / 2.75) / (D / BW)

def product(ball_scale):
    """Base kept, ball scaled about its bottom point (bigger ball sits in the same base hole)."""
    im = P.copy().convert('RGBA')
    cutm = ndimage.binary_fill_holes(g); cutm[ybase_bot + 4:] = False
    cutm = ndimage.binary_dilation(cutm, iterations=3)
    im.putalpha(Image.fromarray((cutm * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(3)))
    if ball_scale != 1:
        r = D / 2 + 6
        ball = P.crop((int(bcx - r), int(bcy - r), int(bcx + r), int(bcy + r))).convert('RGBA')
        m = Image.new('L', ball.size, 0); ImageDraw.Draw(m).ellipse([6, 6, ball.width - 7, ball.height - 7], fill=255)
        ball.putalpha(m.filter(ImageFilter.GaussianBlur(3)))
        # keep only the part above the base rim so the base front stays in front of the ball
        nb = ball.resize((int(ball.width * ball_scale),) * 2, Image.LANCZOS)
        bottom = bcy + D / 2  # ball bottom point stays put
        big = Image.new('RGBA', (int(P.width * 1.6), int(P.height * 1.4)), (0, 0, 0, 0))
        ox, oy = (big.width - P.width) // 2, big.height - P.height
        big.alpha_composite(im, (ox, oy))
        nx = int(ox + bcx - nb.width / 2); ny = int(oy + bottom + 6 * ball_scale - nb.height)
        layer = Image.new('RGBA', big.size, (0, 0, 0, 0)); layer.alpha_composite(nb, (nx, ny))
        # base front (below the rim line) is drawn over the ball again
        rim = int(oy + bcy + D * 0.36)
        front = big.crop((0, rim, big.width, big.height))
        base_only = Image.new('RGBA', big.size, (0, 0, 0, 0)); base_only.alpha_composite(im, (ox, oy)); front = base_only.crop((0, rim, big.width, big.height))
        big.alpha_composite(layer); big.alpha_composite(front, (0, rim))
        return big, ox, oy
    return im, 0, 0

c = Image.new('RGBA', (2000, 2000), CREAM + (255,)); d = ImageDraw.Draw(c)
ctext(d, 95, "Product Details", font('pf.ttf', 138, 700), INK)
ctext(d, 262, "Personalized Our Moon Crystal Ball Night Light", font('hk.ttf', 46, 500), STONE)
d.line([(890, 345), (1110, 345)], fill=CLAY, width=4)
ctext(d, 385, "TWO SIZES", font('hk.ttf', 40, 700), CLAY, track=3)

# dark photo panel
px0, py0, px1, py1 = 140, 460, 1860, 1215
mask = Image.new('L', c.size, 0); ImageDraw.Draw(mask).rounded_rectangle([px0, py0, px1, py1], 28, fill=255)
panel = Image.new('RGBA', c.size, (14, 12, 10, 255))
floor = py1 - 55  # base bottom line inside the panel
PX = 1 / 2.75 * 0  # placeholder
base_w_px = None
items = [(F8, 560, "3.2 in  (8 cm)"), (F8 * 1.25, 1320, "4 in  (10 cm)")]
dims = []
for s, cx, label in items:
    im, ox, oy = product(s)
    # scale so the BASE is the same width in both (true ratio): base width = 7 cm -> 330 px
    bw = widths[int(bcy + D / 2) + 40]
    k = 320 / bw
    im = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    x = int(cx - (ox + bcx) * k); y = int(floor - (oy + ybase_bot) * k)
    sh = Image.new('RGBA', c.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([cx - 260, floor - 22, cx + 260, floor + 26], fill=(255, 190, 120, 70))
    panel.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    panel.alpha_composite(im, (x, y))
    dims.append((cx - D * s * k / 2, cx + D * s * k / 2, label))
glow = Image.new('RGBA', c.size, (0, 0, 0, 0))
c.paste(panel, (0, 0), mask)
d = ImageDraw.Draw(c)
for x0, x1, label in dims: hdim(d, x0, x1, 1290, label, 42)
ctext(d, 1340, "Ball diameter. Both sit on the same wooden LED base, 2.75 in (7 cm) wide.", font('hk.ttf', 34, 400), STONE)

# cards
S = Image.open(H + 'sp_engraved_on_black.png').convert('RGB')
moon = S.crop((int(bcx - D * 0.2), int(bcy - D * 0.22), int(bcx + D * 0.2), int(bcy + D * 0.18)))
glass = S.crop((int(bcx - D * 0.56), int(bcy - D * 0.56), int(bcx - D * 0.18), int(bcy - D * 0.18)))
M = H + '../00_cong0/mockup/'
basei = Image.open(M + 'l_032.png').convert('RGBA'); wb = Image.new('RGBA', basei.size, (255, 255, 255, 255)); wb.alpha_composite(basei)
basei = wb.convert('RGB').crop((0, 270, 470, 713))
usb = Image.open(M + 'l_038.png').convert('RGBA'); wu = Image.new('RGBA', usb.size, (236, 229, 216, 255)); wu.alpha_composite(usb)
usb = wu.convert('RGB').crop((0, 0, 330, 330))
gl = Image.open(M + 'l_014.png').convert('RGBA'); wg = Image.new('RGBA', (900, 900), (236, 229, 216, 255)); wg.alpha_composite(gl, (90, 87)); glass = wg.convert('RGB')
cards = [(circle(glass, 220), "K5 crystal", "Clear, sturdy\nglass ball"),
         (circle(moon, 220), "Laser engraved", "Inside the glass,\nwill not fade"),
         (circle(basei, 220), "Wooden LED base", "Warm-white glow,\n0.8 in (2 cm) tall"),
         (circle(usb, 220), "USB powered", "Any USB port,\ncharger or laptop")]
cw, gap = 400, 26; x0 = (2000 - (4 * cw + 3 * gap)) // 2
for i, (im, t, s) in enumerate(cards): card(c, x0 + i * (cw + gap), 1412, cw, 446, im, t, s)
ctext(d, 1902, "Made to order, one at a time.", font('pf.ttf', 44, 600), CLAY)
out = H + '../build/anh/12_product_details.png'
c.convert('RGB').save(out); print('wrote', out)
