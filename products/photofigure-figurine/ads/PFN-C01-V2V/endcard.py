"""PhotoFigure end card mockups for the C01 remake (stills to choose from before the animated version is built).
Brand from products/photofigure-figurine/brand/README.md: cream #FAF7F0, red #BE0C1D, dark #1E2525, Lora + Inter,
the live logo PNG. The figure is the real front cutout from the turnaround (never generated or redrawn here).
  /usr/local/bin/python3 endcard.py   -> cuts/ENDCARD-OPTIONS.jpg (+ one PNG per option)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PF = os.path.join(HERE, "..", "..")
BRAND = os.path.join(PF, "brand")
FIG = os.path.join(PF, "turnaround", "man-dog-bench", "cutouts", "01-front.png")
CREAM, RED, DARK, SAND = (250, 247, 240), (190, 12, 29), (30, 37, 37), (244, 238, 224)
W, H = 1080, 1920


def font(name, size, wght):
    f = ImageFont.truetype(os.path.join(BRAND, "fonts", name), size)
    try:
        f.set_variation_by_axes([wght] if name == "Lora.ttf" else [14, wght])
    except Exception:
        pass
    return f


def logo(width, color):
    lg = Image.open(os.path.join(BRAND, "photofigure-logo.png")).convert("RGBA")
    lg = lg.resize((width, round(lg.height * width / lg.width)), Image.LANCZOS)
    solid = Image.new("RGBA", lg.size, color + (255,))
    solid.putalpha(lg.getchannel("A"))
    return solid


def centred(d, y, text, f, fill):
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)


def card(tagline, cta, logo_color, logo_top):
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    fig = Image.open(FIG).convert("RGBA")
    fh = 560
    fig = fig.resize((round(fig.width * fh / fig.height), fh), Image.LANCZOS)
    fig_y = 450 if logo_top else 330
    d.ellipse([200, fig_y + fh - 50, 880, fig_y + fh + 25], fill=SAND)  # soft floor shadow under the base
    im.paste(fig, ((W - fig.width) // 2, fig_y), fig)
    lg = logo(520 if logo_top else 440, logo_color)
    ty = fig_y + fh + 40
    size = 74
    while d.textlength(tagline, font=font("Lora.ttf", size, 600)) > 900:  # keep 6% side margins (Meta safe zone)
        size -= 2
    centred(d, ty + (74 - size) // 2, tagline, font("Lora.ttf", size, 600), DARK)
    centred(d, ty + 105, "Made from one photo. Hand-painted.", font("Inter.ttf", 40, 400), (84, 87, 84))
    bw, bh, by = 420, 104, ty + 190
    d.rectangle([(W - bw) / 2, by, (W + bw) / 2, by + bh], fill=RED)
    fcta = font("Inter.ttf", 46, 600)
    d.text(((W - d.textlength(cta, font=fcta)) / 2, by + 24), cta, font=fcta, fill=CREAM)
    if logo_top:
        im.paste(lg, ((W - lg.width) // 2, 300), lg)
        centred(d, by + bh + 34, "photofigure.net", font("Inter.ttf", 40, 500), DARK)
    else:
        im.paste(lg, ((W - lg.width) // 2, by + bh + 40), lg)
        centred(d, by + bh + 40 + lg.height + 10, "photofigure.net", font("Inter.ttf", 38, 500), DARK)
    return im


if __name__ == "__main__":
    OPTIONS = [
        ("A", "Someone to hold again.", "Make yours", (30, 37, 37), True),
        ("B", "Your photo, turned into them.", "Make yours", RED, True),
        ("C", "One photo. Forever together.", "Create yours", RED, False),
    ]
    out = os.path.join(HERE, "cuts")
    cards = []
    for name, tag, cta, col, top in OPTIONS:
        c = card(tag, cta, col, top)
        c.save(os.path.join(out, "ENDCARD-%s.png" % name))
        cards.append((name, c))
    sheet = Image.new("RGB", (3 * 560 + 40, 1000 + 60), "white")
    sd = ImageDraw.Draw(sheet)
    for k, (name, c) in enumerate(cards):
        x = 10 + k * 570
        sheet.paste(c.resize((540, 960)), (x, 60))
        sd.text((x + 10, 15), "Option " + name, font=font("Inter.ttf", 32, 600), fill=DARK)
    sheet.save(os.path.join(out, "ENDCARD-OPTIONS.jpg"), quality=92)
    print("saved", os.path.join(out, "ENDCARD-OPTIONS.jpg"))
