#!/usr/bin/env python3
"""Build the PFN-DL-C0 cut (9:16 and 4:5) from recipe.json.

  PY=~/.local/share/rea-video/.venv/bin/python3
  $PY build_cut.py recipe.json            # renders both formats into ../cuts/
  $PY build_cut.py recipe.json sheet      # + one-frame-per-0.5s contact sheets into ../qa/

Recipe: shots [{src, in, dur, push:[z0,z1], logo:{x,y,w}, y45}], captions [{text, emoji, start, end, y916, y45}],
music {src, offset, gain}. A still src (.png) becomes a clip with an edit push; logo is composited on the still
before the push so it stays locked to the box. Captions: TikTok native look (white, black outline, no box).
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 24, 1080, 1920
FONT = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 58, index=10)
EMOJI = ImageFont.truetype("/System/Library/Fonts/Apple Color Emoji.ttc", 160)
STROKE = 5


def run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if r.returncode:
        sys.exit("ffmpeg failed:\n" + r.stderr[-1500:])


def emoji_img(ch, h):
    im = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=EMOJI, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


def caption_png(text, emoji, path, maxw=860, size=52, style="box"):
    """style "box": white rounded box, black text (TikTok classic); "outline": white text, black outline."""
    font = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", size, index=10)
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) + (size + 12 if emoji else 0) > maxw and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    lh = round(size * 1.22)
    em = emoji_img(emoji, round(size * 0.93)) if emoji else None
    widths = [font.getlength(ln) + ((em.width + 12) if em and i == len(lines) - 1 else 0) for i, ln in enumerate(lines)]
    padx, pady = round(size * 0.55), round(size * 0.35)
    bw, bh = int(max(widths)) + 2 * padx, lh * len(lines) + 2 * pady
    im = Image.new("RGBA", (W, bh + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0 = (W - bw) // 2
    if style == "box":
        d.rounded_rectangle((x0, 10, x0 + bw, 10 + bh), radius=round(size * 0.45), fill=(255, 255, 255, 245))
    for i, ln in enumerate(lines):
        x, y = (W - widths[i]) / 2, 10 + pady + i * lh
        if style == "box":
            d.text((x, y), ln, font=font, fill=(10, 10, 10))
        else:
            d.text((x, y), ln, font=font, fill="white", stroke_width=STROKE, stroke_fill="black")
        if em and i == len(lines) - 1:
            im.alpha_composite(em, (round(x + font.getlength(ln) + 12), y + 4))
    im.save(path)
    return im.height


def still_with_logo(src, logo, out, fill=1.0, crop_y=None):
    """Fit the still to the frame (cover), scale by `fill`, crop at crop_y (default centred), then the logo."""
    im = Image.open(src).convert("RGB")
    s = max(W / im.width, H / im.height) * fill
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    y0 = (im.height - H) // 2 if crop_y is None else crop_y
    im = im.crop(((im.width - W) // 2, y0, (im.width - W) // 2 + W, y0 + H))
    if logo:
        lg = Image.open(os.path.join(HERE, logo["src"])).convert("RGBA")
        lg = lg.resize((logo["w"], round(lg.height * logo["w"] / lg.width)), Image.LANCZOS)
        # multiply blend: the ink takes the box's light and texture, so it reads printed, not pasted
        from PIL import ImageChops
        x0, y0 = logo["x"] - lg.width // 2, logo["y"] - lg.height // 2
        region = im.crop((x0, y0, x0 + lg.width, y0 + lg.height))
        inked = ImageChops.multiply(region, lg.convert("RGB"))
        region.paste(inked, (0, 0), lg.getchannel("A"))
        im.paste(region, (x0, y0))
    im.save(out)


def segment(shot, i, tmp, fmt):
    src = os.path.join(HERE, shot["src"])
    out = os.path.join(tmp, f"seg{i}_{fmt}.mp4")
    z0, z1 = shot.get("push", [1.0, 1.0])
    n = round(shot["dur"] * FPS)
    # push about the shot's anchor (default centre); expressed as a crop of a 2x upscale for smooth motion
    ax, ay = shot.get("anchor", [0.5, 0.5])
    zexpr = f"({z0}+({z1}-{z0})*n/{max(n - 1, 1)})"
    crop = (f"scale={2*W}:{2*H},crop=w='{2*W}/{zexpr}':h='{2*H}/{zexpr}':"
            f"x='({2*W}-{2*W}/{zexpr})*{ax}':y='({2*H}-{2*H}/{zexpr})*{ay}',scale={W}:{H}")
    base = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1"
    vf = base + "," + crop
    if fmt == "45":
        vf += f",crop={W}:1350:0:{shot.get('y45', 285)}"
    if src.endswith(".png"):
        still = os.path.join(tmp, f"still{i}.png")
        still_with_logo(src, shot.get("logo"), still, shot.get("fill", 1.0), shot.get("crop_y"))
        cmd = ["ffmpeg", "-y", "-loop", "1", "-i", still, "-frames:v", str(n), "-vf", vf]
    else:
        cmd = ["ffmpeg", "-y", "-ss", str(shot["in"]), "-i", src, "-frames:v", str(n), "-an", "-vf", vf]
    run(cmd + ["-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", out])
    return out


def build(recipe, fmt, tmp):
    r = json.load(open(recipe))
    segs = [segment(s, i, tmp, fmt) for i, s in enumerate(r["shots"])]
    body = os.path.join(tmp, f"body_{fmt}.mp4")
    # a shot's "xfade_in": seconds of dissolve from the previous shot (overlap; the shot's dur includes it)
    ins, chain, last_v, t_end = [], [], "n0", 0.0
    for i, (s, seg) in enumerate(zip(r["shots"], segs)):
        ins += ["-i", seg]
        chain.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={FPS},format=yuv420p,setsar=1,settb=AVTB[n{i}]")
        d = round(s["dur"] * FPS) / FPS
        if i == 0:
            t_end = d
            continue
        xf = s.get("xfade_in", 0)
        if xf:
            chain.append(f"[{last_v}][n{i}]xfade=transition=fade:duration={xf}:offset={t_end - xf:.4f}[x{i}]")
            t_end += d - xf
        else:
            chain.append(f"[{last_v}][n{i}]concat=n=2:v=1:a=0[x{i}]")
            t_end += d
        last_v = f"x{i}"
    run(["ffmpeg", "-y", *ins, "-filter_complex", ";".join(chain), "-map", f"[{last_v}]",
         "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(FPS), body])
    total = round(t_end * FPS) / FPS
    inputs, filt, last = ["-i", body], [], "0:v"
    for k, c in enumerate(r["captions"]):
        png = os.path.join(tmp, f"cap{k}.png")
        h = caption_png(c["text"], c.get("emoji"), png, c.get("maxw", 860), c.get("size", 52), c.get("style", "box"))
        y = c["y916"] if fmt == "916" else c["y45"]
        inputs += ["-i", png]
        filt.append(f"[{last}][{k + 1}:v]overlay=0:{y - h // 2}:enable='between(t,{c['start']},{c['end'] - 0.001})'[v{k}]")
        last = f"v{k}"
    m = r["music"]
    inputs += ["-ss", str(m["offset"]), "-i", os.path.join(HERE, m["src"])]
    ai = len(r["captions"]) + 1
    filt.append(f"[{ai}:a]atrim=0:{total},afade=t=in:d=0.4,afade=t=out:st={total - 1.2}:d=1.2,"
                f"loudnorm=I=-17.2:TP=-1.5:LRA=11[a]")
    out = os.path.join(HERE, "..", "cuts", f"{r['name']}_{fmt}_{r['version']}.mp4")
    run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", f"[{last}]", "-map", "[a]",
         "-t", str(total), "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
         "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])
    print("built", os.path.relpath(out), f"{total:.2f}s")
    return out


def sheet(path, step=0.5):
    tmp = tempfile.mkdtemp()
    run(["ffmpeg", "-y", "-i", path, "-vf", f"fps={1 / step},scale=270:-1", os.path.join(tmp, "f%03d.png")])
    fr = sorted(os.listdir(tmp))
    ims = [Image.open(os.path.join(tmp, f)) for f in fr]
    cols = 8
    w, h = ims[0].size
    s = Image.new("RGB", (cols * w, -(-len(ims) // cols) * (h + 22)), "white")
    d = ImageDraw.Draw(s)
    for k, im in enumerate(ims):
        x, y = (k % cols) * w, (k // cols) * (h + 22)
        s.paste(im, (x, y + 22)); d.text((x + 4, y + 4), f"{k * step:.1f}s", fill="black")
    out = os.path.join(HERE, "..", "qa", os.path.basename(path).replace(".mp4", "-sheet.jpg"))
    s.save(out, quality=85)
    print("sheet", os.path.relpath(out))


if __name__ == "__main__":
    tmp = tempfile.mkdtemp()
    outs = [build(sys.argv[1], f, tmp) for f in ("916", "45")]
    if len(sys.argv) > 2 and sys.argv[2] == "sheet":
        for o in outs:
            sheet(o)
