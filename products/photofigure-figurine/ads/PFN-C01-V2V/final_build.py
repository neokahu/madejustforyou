"""Final PhotoFigure grandma ad: 9:16 and 4:5, from the approved pieces (edit only, no generation).

  body   cuts/C2-B1-B2-B3r1-B5r1-smooth.mp4 (B1, B2, B3-r1, B5-r1, 0.3/0.3/0.6 s crossfades), 21.3 s
  end    ../PFN-DL-C0/_recovered/CLIP-S4-v2.mp4 (figure held in front of its source photo, pull-back), 0.6 s dissolve in
  card   end card option A (owner pick 2026-12-25), 0.5 s dissolve in, slow push-in, 3.5 s
Captions are the four cards in captions.py (same words and timing). 4:5 follows the earlier house method
(marketing/facebook-ads/MJ4U-003-C0/reframe_45.py): 1080x1350, ONE fixed crop per shot (the grandma beats share one,
so no jump inside a crossfade), captions re-placed with >= 10 % bottom clear (box bottom <= 1215), end card laid out
natively at 4:5 (never cropped).
  /usr/local/bin/python3 final_build.py      -> cuts/PFN-C01-grandma-FINAL-9x16.mp4, cuts/PFN-C01-grandma-FINAL-4x5.mp4
"""
import os, subprocess, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CUTS = os.path.join(HERE, "cuts")
BODY = os.path.join(CUTS, "C2-B1-B2-B3r1-B5r1-smooth.mp4")
S4 = os.path.join(HERE, "..", "PFN-DL-C0", "_recovered", "CLIP-S4-v2.mp4")
BODY_LEN, S4_LEN, CARD_LEN, X1, X2 = 21.3, 4.064, 3.5, 0.6, 0.5
CROP_BODY_Y0, CROP_S4_Y0, H45 = 300, 200, 1350   # 4:5 windows (source px); chosen from the face/figure band maps
BOTTOM_MAX_45 = 1215                               # caption box bottom on 4:5 (>= 10 % clear)

import captions as C                               # same cards, font and box style as the 9:16 captions
import endcard as E


def caption_layers(w, h, y_shift, bottom_max):
    """One full-frame transparent PNG per card, placed for this format."""
    from PIL import ImageDraw
    files = []
    for i, (a, b, text, yc) in enumerate(C.CARDS):
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        lines = C.wrap(text, d)
        lh, box_h = 68, 68 * len(lines) + 36
        box_w = max(d.textlength(l, font=C.FONT) for l in lines) + 70
        y = yc - y_shift
        y = min(y, bottom_max - box_h / 2)
        x0, y0 = (w - box_w) / 2, y - box_h / 2
        d.rounded_rectangle([x0, y0, x0 + box_w, y0 + box_h], radius=26, fill=(0, 0, 0, 150))
        for k, l in enumerate(lines):
            d.text(((w - d.textlength(l, font=C.FONT)) / 2, y0 + 16 + k * lh), l, font=C.FONT, fill=(255, 255, 255))
        p = os.path.join(CUTS, "_cap%d_%dx%d.png" % (i, w, h))
        img.save(p)
        files.append((p, a, b, y))
    return files


def endcard_45():
    """End card A laid out natively at 1080x1350 (smaller figure, same text, logo and button)."""
    from PIL import ImageDraw
    im = Image.new("RGB", (1080, 1350), E.CREAM)
    d = ImageDraw.Draw(im)
    lg = E.logo(440, (30, 37, 37))
    im.paste(lg, ((1080 - lg.width) // 2, 70), lg)
    fig = Image.open(E.FIG).convert("RGBA")
    fh = 460
    fig = fig.resize((round(fig.width * fh / fig.height), fh), Image.LANCZOS)
    fy = 70 + lg.height + 30
    d.ellipse([230, fy + fh - 45, 850, fy + fh + 20], fill=E.SAND)
    im.paste(fig, ((1080 - fig.width) // 2, fy), fig)
    ty = fy + fh + 40
    E.centred(d, ty, "Someone to hold again.", E.font("Lora.ttf", 70, 600), E.DARK)
    E.centred(d, ty + 95, "Made from one photo. Hand-painted.", E.font("Inter.ttf", 38, 400), (84, 87, 84))
    bw, bh, by = 400, 96, ty + 170
    d.rectangle([(1080 - bw) / 2, by, (1080 + bw) / 2, by + bh], fill=E.RED)
    f = E.font("Inter.ttf", 44, 600)
    d.text(((1080 - d.textlength("Make yours", font=f)) / 2, by + 22), "Make yours", font=f, fill=E.CREAM)
    E.centred(d, by + bh + 26, "photofigure.net", E.font("Inter.ttf", 38, 500), E.DARK)
    p = os.path.join(CUTS, "ENDCARD-A-4x5.png")
    im.save(p)
    return p


def build(w, h, body_crop, s4_crop, card_png, caps, out):
    fps = 30
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", BODY, "-i", S4, "-loop", "1", "-t", str(CARD_LEN), "-i", card_png]
    for p, *_ in caps:
        cmd += ["-loop", "1", "-t", str(BODY_LEN), "-i", p]
    zp = "scale=%d:%d,zoompan=z='min(1+0.0009*on,1.09)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=%d:s=%dx%d:fps=%d" % (
        round(w * 1.1), round(h * 1.1), int(CARD_LEN * fps), w, h, fps)
    fc = ["[0:v]fps=%d,%s,format=yuv420p,setpts=PTS-STARTPTS,settb=1/%d[b0]" % (fps, body_crop, fps)]
    prev = "[b0]"
    for i, (p, a, b, _) in enumerate(caps):
        fc.append("[%d:v]format=rgba,fade=in:st=%.2f:d=0.25:alpha=1,fade=out:st=%.2f:d=0.25:alpha=1[k%d]" % (3 + i, a, b - 0.25, i))
        fc.append("%s[k%d]overlay=0:0:enable='between(t,%.2f,%.2f)',settb=1/%d[c%d]" % (prev, i, a, b, fps, i))
        prev = "[c%d]" % i
    fc.append("[1:v]fps=%d,%s,format=yuv420p,setpts=PTS-STARTPTS,settb=1/%d[s4]" % (fps, s4_crop, fps))
    fc.append("[2:v]%s,format=yuv420p,setpts=PTS-STARTPTS,settb=1/%d[ec]" % (zp, fps))
    o1 = BODY_LEN - X1
    o2 = o1 + S4_LEN - X2
    fc.append("%s[s4]xfade=transition=fade:duration=%.2f:offset=%.3f[x1]" % (prev, X1, o1))
    fc.append("[x1][ec]xfade=transition=fade:duration=%.2f:offset=%.3f[v]" % (X2, o2))
    total = o2 + CARD_LEN
    fc.append("[0:a]afade=t=out:st=%.2f:d=%.2f,apad=whole_dur=%.3f[a]" % (o1, X1 + 0.2, total))
    cmd += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", "%.3f" % total,
            "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", out]
    subprocess.run(cmd, check=True)
    print("saved", out, "%.2f s" % total)


# 9:16: captions where captions.py placed them, end card A as rendered by endcard.py
E_A = os.path.join(CUTS, "ENDCARD-A.png")
caps916 = caption_layers(1080, 1920, 0, 1920)
build(1080, 1920, "scale=1080:1920", "scale=1080:1920", E_A, caps916,
      os.path.join(CUTS, "PFN-C01-grandma-FINAL-9x16.mp4"))
# 4:5: fixed crops, captions shifted into the crop and kept above the 10 % bottom margin, native 4:5 end card
caps45 = caption_layers(1080, H45, CROP_BODY_Y0, BOTTOM_MAX_45)
for p, a, b, y in caps45:
    print("4:5 card %.1f-%.1f centre y %d (source y %d)" % (a, b, y, y + CROP_BODY_Y0))
build(1080, H45, "crop=1080:%d:0:%d" % (H45, CROP_BODY_Y0), "crop=1080:%d:0:%d" % (H45, CROP_S4_Y0), endcard_45(), caps45,
      os.path.join(CUTS, "PFN-C01-grandma-FINAL-4x5.mp4"))
for f in os.listdir(CUTS):
    if f.startswith("_cap"):
        os.remove(os.path.join(CUTS, f))
