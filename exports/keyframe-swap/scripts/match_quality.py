#!/usr/local/bin/python3
"""Bring a reference image down to the quality of the source video, for a video-to-video swap.

Owner 2026-12-23: "pay attention the quality of original video. the original quality low so image and background
must have same quality." A clean 4K reference behind or inside a soft, compressed phone video reads as pasted.
Owner 2026-12-24: "Every thing looking to crispy clear" (key frames for the key-frame method go through here too).

  python3 ~/.claude/skills/keyframe-swap/scripts/match_quality.py <source video> <image> <out.jpg> [--at <seconds>]

Measures one source frame (default: the middle) and matches, in this order:
- resolution: the image is resized to the video's frame size;
- softness: Gaussian blur until the image's detail (variance of the Laplacian) is no higher than the frame's;
- colour: each channel's mean and spread moved to the frame's (mild, 70 % of the way, so the room keeps its own colours);
- grain: noise at the frame's noise level (measured in flat areas);
- compression: saved as JPEG at quality 55, like a re-encoded phone upload.
Prints the before/after numbers as JSON. Free, no model. Rewritten 2026-12-24 after the Desktop wipe.
"""
import io, json, subprocess, sys

from PIL import Image, ImageChops, ImageFilter, ImageStat

LAPLACE = ImageFilter.Kernel((3, 3), [0, 1, 0, 1, -4, 1, 0, 1, 0], scale=1, offset=128)


def frame(video, at):
    if at is None:
        d = float(json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json",
                                             video], capture_output=True, text=True, check=True).stdout)["format"]["duration"])
        at = d / 2
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(at), "-i", video, "-frames:v", "1", "-f", "image2pipe",
                          "-vcodec", "png", "-"], capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGB")


def detail(im):
    """Variance of the Laplacian on the grey image: higher = sharper."""
    return ImageStat.Stat(im.convert("L").filter(LAPLACE)).var[0]


def noise(im):
    """Noise level: spread of (image - slightly blurred image) in the flattest 20 % of 16 px blocks."""
    g = im.convert("L")
    diff = [abs(a - b) for a, b in zip(g.tobytes(), g.filter(ImageFilter.GaussianBlur(1.0)).tobytes())]
    w, h = g.size
    blocks = []
    for y in range(0, h - 16, 16):
        for x in range(0, w - 16, 16):
            box = g.crop((x, y, x + 16, y + 16))
            blocks.append((ImageStat.Stat(box).stddev[0], x, y))
    blocks.sort()
    flat = blocks[: max(1, len(blocks) // 5)]
    vals = [diff[(y + j) * w + x + i] for _, x, y in flat for j in range(16) for i in range(16)]
    m = sum(vals) / len(vals)
    return (sum((v - m) ** 2 for v in vals) / len(vals)) ** 0.5


def main():
    a = sys.argv[1:]
    if len(a) < 3:
        sys.exit(__doc__)
    at = float(a[a.index("--at") + 1]) if "--at" in a else None
    src = frame(a[0], at)
    img = Image.open(a[1]).convert("RGB").resize(src.size, Image.LANCZOS)
    d_src, d_before = detail(src), detail(img)
    r = 0.0
    out = img
    while detail(out) > d_src and r < 4.0:
        r += 0.25
        out = img.filter(ImageFilter.GaussianBlur(r))
    # colour: move each channel's mean and spread 70 % of the way to the frame's
    s_src, s_img = ImageStat.Stat(src), ImageStat.Stat(out)
    bands = []
    for i, band in enumerate(out.split()):
        m0, sd0, m1, sd1 = s_img.mean[i], s_img.stddev[i] or 1, s_src.mean[i], s_src.stddev[i] or 1
        tm, ts = m0 + 0.7 * (m1 - m0), sd0 + 0.7 * (sd1 - sd0)
        bands.append(band.point(lambda v, m0=m0, sd0=sd0, tm=tm, ts=ts: max(0, min(255, int((v - m0) / sd0 * ts + tm)))))
    out = Image.merge("RGB", bands)
    n_src, n_out = noise(src), noise(out)
    add = max(0.0, n_src - n_out)
    if add > 0.05:
        g = Image.effect_noise(out.size, add).convert("L")
        out = ImageChops.add(out, Image.merge("RGB", (g, g, g)), offset=-128)
    out.save(a[2], "JPEG", quality=55)
    print(json.dumps({"source_frame": list(src.size), "detail_source": round(d_src, 1), "detail_before": round(d_before, 1),
                      "detail_after": round(detail(Image.open(a[2])), 1), "blur_radius": r, "noise_source": round(n_src, 2),
                      "noise_added": round(add, 2), "out": a[2]}))


if __name__ == "__main__":
    main()
