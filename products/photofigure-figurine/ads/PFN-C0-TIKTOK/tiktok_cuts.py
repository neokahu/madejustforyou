"""TikTok versions of the two approved PhotoFigure ads (edit only, no generation; owner 2026-12-26: "do items 1-5").

Why: TikTok's caption, buttons and CTA cover everything below y 1260 on 1080x1920 and the right edge below y 840
(marketing/facebook-ads/TIKTOK-ADS-PLAYBOOK.md, safe zone). The Meta cuts have caption cards and the end-card
button/URL there. Here every card sits in the top strip (y ~330) or above y 1260 with its box kept left of x ~820,
and the end card is laid out above y 1260. Same words, same timing, same footage and music as the approved cuts.

  grandma  27.8 s  PFN-C01-V2V body + S4 + end card, cards re-placed          -> cuts/PFN-C01-grandma-TT-9x16.mp4
  grandma  15.5 s  one 3.6 s window per caption beat, end card, no S4 shot   -> cuts/PFN-C01-grandma-TT15-9x16.mp4
  laughing 15.1 s  PFN-TT-V2V remake + its end card, cards re-placed         -> cuts/PFN-TT-laughing-man-TT-9x16.mp4
  /usr/local/bin/python3 tiktok_cuts.py
"""
import os, subprocess, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ADS = os.path.dirname(HERE)
GM = os.path.join(ADS, "PFN-C01-V2V")
LM = os.path.join(ADS, "PFN-TT-V2V")
CUTS = os.path.join(HERE, "cuts")
sys.path.insert(0, GM)
import captions as C   # card font and box style
import endcard as E    # brand colours, fonts, logo

W, H, FPS = 1080, 1920, 30
TOP_Y = 330            # top strip centre: box clears TikTok's top 240 px and stays above her head
LEFT_X, LEFT_TEXT = 120, 600   # cards below y 840 are left-aligned so the right-side buttons never cover them

GM_BODY = os.path.join(GM, "cuts", "C2-B1-B2-B3r1-B5r1-smooth.mp4")
GM_S4 = os.path.join(ADS, "PFN-DL-C0", "_recovered", "CLIP-S4-v2.mp4")
GM_MUSIC = os.path.join(GM, "music", "lyria-1225.mp3")
LM_SRC = os.path.join(LM, "cuts", "BwT3qFjqOaDRObppoFZpwQveS714lqiQCiNUEXSu.mp4")
LM_MUSIC = os.path.join(LM, "music", "PICK.mp3")
LM_FIG = os.path.join(LM, "refs", "FIG-CARIC-cutout.png")

# (start, end, text, y centre) on the output timeline. Words and timing as approved; only y changes.
GM_CARDS = [(0.3, 4.6, "Grandma opened one small gift from the family.", TOP_Y),   # was 1565 (under TikTok UI)
            (4.9, 8.7, "Inside, from one old photo: Grandpa and Max.", 845),
            (9.0, 13.1, "But she hadn't seen them together in years.", 1035),
            (13.5, 19.4, "So she held them close and couldn't speak.", TOP_Y)]   # was 1565
LM_CARDS = [(0.2, 3.4, "His friends called it a joke gift.", 1150),               # was 1410
            (3.6, 7.0, "But inside was a tiny version of him.", 360),
            (7.2, 9.2, "He couldn't stop laughing.", 360),
            (9.4, 11.5, "So he held up his twin.", 1150)]                         # was 1410


def card_png(text, yc, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    low = yc + 100 > 840
    lines = C.wrap(text, d, LEFT_TEXT if low else 860)
    box_h = 68 * len(lines) + 36
    box_w = max(d.textlength(l, font=C.FONT) for l in lines) + 70
    x0, y0 = (LEFT_X if low else (W - box_w) / 2), yc - box_h / 2
    assert y0 >= 240 and y0 + box_h <= 1260, (text, y0, box_h)
    d.rounded_rectangle([x0, y0, x0 + box_w, y0 + box_h], radius=26, fill=(0, 0, 0, 150))
    for k, l in enumerate(lines):
        lx = x0 + (box_w - d.textlength(l, font=C.FONT)) / 2
        d.text((lx, y0 + 16 + k * 68), l, font=C.FONT, fill=(255, 255, 255))
    img.save(path)
    return path


def end_card(fig_path, tagline, path):
    """End card A (logo, figure, tagline, line, button, URL) with everything above y 1260."""
    im = Image.new("RGB", (W, H), E.CREAM)
    d = ImageDraw.Draw(im)
    lg = E.logo(420, E.DARK)
    im.paste(lg, ((W - lg.width) // 2, 250), lg)
    fig = Image.open(fig_path).convert("RGBA")
    fh = 420
    fig = fig.resize((round(fig.width * fh / fig.height), fh), Image.LANCZOS)
    fy = 250 + lg.height + 35
    d.ellipse([240, fy + fh - 45, 840, fy + fh + 20], fill=E.SAND)
    im.paste(fig, ((W - fig.width) // 2, fy), fig)
    ty = fy + fh + 40
    size = 72
    while d.textlength(tagline, font=E.font("Lora.ttf", size, 600)) > 880:
        size -= 2
    E.centred(d, ty, tagline, E.font("Lora.ttf", size, 600), E.DARK)
    E.centred(d, ty + 95, "Made from one photo. Hand-painted.", E.font("Inter.ttf", 38, 400), (84, 87, 84))
    bw, bh, by = 400, 96, ty + 160
    d.rectangle([(W - bw) / 2, by, (W + bw) / 2, by + bh], fill=E.RED)
    f = E.font("Inter.ttf", 44, 600)
    d.text(((W - d.textlength("Make yours", font=f)) / 2, by + 22), "Make yours", font=f, fill=E.CREAM)
    E.centred(d, by + bh + 24, "photofigure.net", E.font("Inter.ttf", 38, 500), E.DARK)
    assert by + bh + 24 + 50 <= 1260, "end card runs under TikTok's UI"
    im.save(path)
    return path


def render(segments, xfades, cards, card_len, music, music_lift, out):
    """segments: [(file, start, end, fit_filter)], joined by xfades (s), then the end card PNG (last segment
    is ('CARD', png)). Captions are overlaid on the joined footage. Clip audio is dropped; music only."""
    cmd, fc, labels = ["ffmpeg", "-v", "error", "-y"], [], []
    n = 0
    for seg in segments:
        if seg[0] == "CARD":
            cmd += ["-loop", "1", "-t", str(card_len), "-i", seg[1]]
            zp = ("scale=%d:%d,zoompan=z='min(1+0.0009*on,1.09)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                  ":d=%d:s=%dx%d:fps=%d" % (round(W * 1.1), round(H * 1.1), int(card_len * FPS), W, H, FPS))
            fc.append("[%d:v]%s,format=yuv420p,setpts=PTS-STARTPTS,settb=1/%d[s%d]" % (n, zp, FPS, n))
        else:
            f, a, b, fit = seg
            cmd += ["-ss", "%.3f" % a, "-t", "%.3f" % (b - a), "-i", f]
            fc.append("[%d:v]fps=%d,%s,format=yuv420p,setpts=PTS-STARTPTS,settb=1/%d[s%d]" % (n, FPS, fit, FPS, n))
        labels.append(("[s%d]" % n, card_len if seg[0] == "CARD" else seg[2] - seg[1]))
        n += 1
    # captions go on the footage before the end card joins
    cap_inputs = []
    for i, (a, b, text, y) in enumerate(cards):
        cmd += ["-loop", "1", "-t", "40", "-i", card_png(text, y, os.path.join(CUTS, "_cap%d.png" % i))]
        cap_inputs.append((n, a, b))
        n += 1
    prev, t = labels[0][0], labels[0][1]
    for k in range(1, len(labels) - 1):
        off = t - xfades[k - 1]
        fc.append("%s%sxfade=transition=fade:duration=%.2f:offset=%.3f[j%d]" % (prev, labels[k][0], xfades[k - 1], off, k))
        prev, t = "[j%d]" % k, off + labels[k][1]
    for i, (idx, a, b) in enumerate(cap_inputs):
        fc.append("[%d:v]format=rgba,fade=in:st=%.2f:d=0.25:alpha=1,fade=out:st=%.2f:d=0.25:alpha=1[k%d]" % (idx, a, b - 0.25, i))
        fc.append("%s[k%d]overlay=0:0:enable='between(t,%.2f,%.2f)',settb=1/%d[o%d]" % (prev, i, a, b, FPS, i))
        prev = "[o%d]" % i
    off = t - xfades[-1]
    fc.append("%s%sxfade=transition=fade:duration=%.2f:offset=%.3f[v]" % (prev, labels[-1][0], xfades[-1], off))
    total = off + card_len
    cmd += ["-stream_loop", "-1", "-i", music]
    vol = ("volume='if(lt(t,%.2f),0.631,if(lt(t,%.2f),0.631+(t-%.2f)/1.6*0.369,1))':eval=frame,"
           % (music_lift, music_lift + 1.6, music_lift)) if music_lift else ""
    fc.append("[%d:a]atrim=0:%.2f,asetpts=PTS-STARTPTS,%safade=t=in:st=0:d=0.4,afade=t=out:st=%.2f:d=1.6,"
              "loudnorm=I=-16:TP=-1.5:LRA=11,volume=-2dB[a]" % (n, total, vol, total - 1.6))
    cmd += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", "%.3f" % total, "-c:v", "libx264",
            "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out]
    subprocess.run(cmd, check=True)
    for f in os.listdir(CUTS):
        if f.startswith("_cap"):
            os.remove(os.path.join(CUTS, f))
    words = sum(len(c[2].split()) for c in cards)
    print("saved %s  %.2f s  %d caption words = %.2f w/s" % (os.path.relpath(out, ADS), total, words, words / total))


if __name__ == "__main__":
    os.makedirs(CUTS, exist_ok=True)
    gm_card = end_card(E.FIG, "Someone to hold again.", os.path.join(CUTS, "ENDCARD-GM-TT.png"))
    lm_card = end_card(LM_FIG, "Your photo, turned into them.", os.path.join(CUTS, "ENDCARD-LM-TT.png"))
    fit = "scale=1080:1920"

    # 1. grandma, full length: body 21.3 s -> S4 (0.6 s dissolve) -> end card (0.5 s dissolve), as the approved cut
    render([(GM_BODY, 0, 21.3, fit), (GM_S4, 0, 4.064, fit), ("CARD", gm_card)], [0.6, 0.5], GM_CARDS, 3.5,
           GM_MUSIC, 20.4, os.path.join(CUTS, "PFN-C01-grandma-TT-9x16.mp4"))

    # 2. grandma 15 s: one 3.6 s window inside each caption's shot, 0.3 s crossfades, straight to the end card
    win = [(0.3, 3.9), (4.9, 8.5), (9.0, 12.6), (14.5, 18.1)]
    segs = [(GM_BODY, a, b, fit) for a, b in win] + [("CARD", gm_card)]
    cards15 = [(3.3 * k + 0.15, 3.3 * k + 3.45, GM_CARDS[k][2], GM_CARDS[k][3]) for k in range(4)]
    render(segs, [0.3, 0.3, 0.3, 0.5], cards15, 2.5, GM_MUSIC, None,
           os.path.join(CUTS, "PFN-C01-grandma-TT15-9x16.mp4"))

    # 3. laughing man: the 12.06 s remake -> end card (0.5 s dissolve), as the approved cut
    render([(LM_SRC, 0, 12.06, "scale=1080:1920:flags=lanczos"), ("CARD", lm_card)], [0.5], LM_CARDS, 3.5,
           LM_MUSIC, None, os.path.join(CUTS, "PFN-TT-laughing-man-TT-9x16.mp4"))
