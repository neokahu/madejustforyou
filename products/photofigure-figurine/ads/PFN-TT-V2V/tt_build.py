"""Laughing-man PhotoFigure ad: the 12 s remake + the brand end card (layout A from the grandma ad, this ad's own
caricature figure, the site headline as tagline), in 9:16 and 4:5. Owner 2026-12-25: "never put signature text over
like that. build the final frame similar to man with the dog." Edit only, no generation.
4:5 follows the house method: one fixed 1350-px window (y0 below), end card laid out natively at 4:5.
Music: if music/PICK.mp3 exists, the clip's own audio is muted and only the music plays (owner rule 2026-12-25),
0.3 s fade in, fade out over the last 1.5 s, -16 LUFS.
  /usr/local/bin/python3 tt_build.py
"""
import os, subprocess, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "PFN-C01-V2V"))
import endcard as E
import captions as C          # same card font and box style as the grandma ad

# Caption cards (owner-approved draft pending the likeness check): text, start, end, y centre on 9:16. Zones per
# CLAUDE.md: lower third (~1300-1520) where his head is high, top strip (~250-470) where the figure close-up or his
# bent-over head fills the lower half. 4:5 keeps the box above the 10 % bottom margin.
CARDS = [(0.2, 3.4, "His friends called it a joke gift.", 1410),
         (3.6, 7.0, "But inside was a tiny version of him.", 360),
         (7.2, 9.2, "He couldn't stop laughing.", 360),
         (9.4, 11.5, "So he held up his twin.", 1410)]


def cap_pngs(w, h, shift, bottom_max):
    from PIL import ImageDraw
    out = []
    for i, (a, b, text, yc) in enumerate(CARDS):
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        lines = C.wrap(text, d, 640); box_h = 68 * len(lines) + 36
        box_w = max(d.textlength(l, font=C.FONT) for l in lines) + 70
        y = min(yc - shift, bottom_max - box_h / 2); x0, y0 = (w - box_w) / 2, y - box_h / 2
        d.rounded_rectangle([x0, y0, x0 + box_w, y0 + box_h], radius=26, fill=(0, 0, 0, 150))
        for k, l in enumerate(lines):
            d.text(((w - d.textlength(l, font=C.FONT)) / 2, y0 + 16 + k * 68), l, font=C.FONT, fill=(255, 255, 255))
        path = os.path.join(HERE, "cuts", "_ttcap%d_%d.png" % (i, h)); img.save(path); out.append((path, a, b))
    return out

E.FIG = os.path.join(HERE, "refs", "FIG-CARIC-cutout.png")
SRC = os.path.join(HERE, "cuts", "BwT3qFjqOaDRObppoFZpwQveS714lqiQCiNUEXSu.mp4")
MUSIC = os.path.join(HERE, "music", "PICK.mp3")
TAG = "Your photo, turned into them."
BODY, X, CARD_LEN, Y0_45 = 12.06, 0.5, 3.5, 110


def card_45(path):
    im = Image.new("RGB", (1080, 1350), E.CREAM)
    d = ImageDraw.Draw(im)
    lg = E.logo(440, (30, 37, 37))
    im.paste(lg, ((1080 - lg.width) // 2, 70), lg)
    fig = Image.open(E.FIG).convert("RGBA")
    fh = 460
    fig = fig.resize((round(fig.width * fh / fig.height), fh), Image.LANCZOS)
    fy = 70 + lg.height + 30
    d.ellipse([300, fy + fh - 40, 780, fy + fh + 18], fill=E.SAND)
    im.paste(fig, ((1080 - fig.width) // 2, fy), fig)
    ty = fy + fh + 40
    E.centred(d, ty, TAG, E.font("Lora.ttf", 66, 600), E.DARK)
    E.centred(d, ty + 92, "Made from one photo. Hand-painted.", E.font("Inter.ttf", 38, 400), (84, 87, 84))
    bw, bh, by = 400, 96, ty + 165
    d.rectangle([(1080 - bw) / 2, by, (1080 + bw) / 2, by + bh], fill=E.RED)
    f = E.font("Inter.ttf", 44, 600)
    d.text(((1080 - d.textlength("Make yours", font=f)) / 2, by + 22), "Make yours", font=f, fill=E.CREAM)
    E.centred(d, by + bh + 26, "photofigure.net", E.font("Inter.ttf", 38, 500), E.DARK)
    im.save(path)


def build(w, h, crop, card, out, caps):
    off = BODY - X
    total = off + CARD_LEN
    zp = ("scale=%d:%d,zoompan=z='min(1+0.0009*on,1.09)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=105:s=%dx%d:fps=30"
          % (round(w * 1.1), round(h * 1.1), w, h))
    fc = ("[0:v]fps=30,scale=1080:1920:flags=lanczos,%s,format=yuv420p,setpts=PTS-STARTPTS,settb=1/30[a];"
          "[1:v]%s,format=yuv420p,setpts=PTS-STARTPTS,settb=1/30[c];") % (crop, zp)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", SRC, "-loop", "1", "-t", str(CARD_LEN), "-i", card]
    prev = "[a]"
    for i, (p, a, b) in enumerate(caps):
        cmd += ["-loop", "1", "-t", str(BODY), "-i", p]
        n = 2 + i
        fc += "[%d:v]format=rgba,fade=in:st=%.2f:d=0.25:alpha=1,fade=out:st=%.2f:d=0.25:alpha=1[k%d];" % (n, a, b - 0.25, i)
        fc += "%s[k%d]overlay=0:0:enable='between(t,%.2f,%.2f)',settb=1/30[o%d];" % (prev, i, a, b, i)
        prev = "[o%d]" % i
    fc += "%s[c]xfade=transition=fade:duration=%.2f:offset=%.2f[v];" % (prev, X, off)
    if os.path.exists(MUSIC):   # mute the clip, music only
        cmd += ["-stream_loop", "-1", "-i", MUSIC]
        fc += ("[%d:a]atrim=0:%.2f,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st=%.2f:d=1.5,"
               "loudnorm=I=-16:TP=-1.5:LRA=11,volume=-0.9dB[au]") % (2 + len(caps), total, total - 1.5)
    else:
        fc += "[0:a]afade=t=out:st=%.2f:d=0.8,apad=whole_dur=%.2f[au]" % (off - 0.3, total)
    cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "[au]", "-t", "%.2f" % total, "-c:v", "libx264",
            "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out]
    subprocess.run(cmd, check=True)
    print("saved", out, "%.2f s" % total, "(music)" if os.path.exists(MUSIC) else "(clip audio)")


C916 = os.path.join(HERE, "cuts", "ENDCARD-TT.png")
C45 = os.path.join(HERE, "cuts", "ENDCARD-TT-4x5.png")
E.card(TAG, "Make yours", (30, 37, 37), True).save(C916)
card_45(C45)
build(1080, 1920, "null", C916, os.path.join(HERE, "cuts", "PFN-TT-laughing-man-9x16.mp4"), cap_pngs(1080, 1920, 0, 1920))
build(1080, 1350, "crop=1080:1350:0:%d" % Y0_45, C45, os.path.join(HERE, "cuts", "PFN-TT-laughing-man-4x5.mp4"),
      cap_pngs(1080, 1350, Y0_45, 1215))
for f in os.listdir(os.path.join(HERE, "cuts")):
    if f.startswith("_ttcap"):
        os.remove(os.path.join(HERE, "cuts", f))
