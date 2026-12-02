#!/usr/bin/env python3
"""MJ4U-133-C0 rough-cut kit (role 06). PIL + numpy + ffmpeg, deterministic.

Commands (run from anywhere; paths in recipes are repo-relative):
  rough.py shared                      build the shared end card segment + loudness-normalised music bed (once per round)
  rough.py build   <recipe.json> [--arms A,B] [--frames 0,240]   render every arm of a concept (body rendered once, streamed to all arms)
  rough.py check   <recipe.json>       probe + measure the encoded files, write <recipe_dir>/rough-selfcheck.json
  rough.py contact <recipe.json>       contact sheets (first/last, every cut +-1 frame, every caption change) as jpg next to the mp4s
  rough.py report  <recipe.json>       write <recipe_dir>/rough-recipe.md (hashes, in/out, transforms, captions, measured self-check)
  rough.py preview <recipe.json> <arm> <frame> [<frame>...]   write single composed frames to the scratch dir for layout checks

See README.md for the recipe format.
"""
import hashlib, json, math, os, re, subprocess, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

KIT = Path(__file__).resolve().parent
ROOT = KIT.parents[3]                      # repo root (…/product-research)
SHARED = json.loads((KIT / "shared.json").read_text())
W, H = SHARED["size"]
FPS = SHARED["fps"]
DEFAULT_DURATION_S = 25.0      # 2026-11-26 owner ruling: 25 s in all 12 ads (recipe duration_s overrides)
NFR = round(DEFAULT_DURATION_S * FPS)
OUT_DIR = ROOT / SHARED["out_dir"]
KIT_DIR = ROOT / SHARED["kit_dir"]
MUSIC_WAV = KIT_DIR / "music_bed_norm.wav"      # 20.0 s bed (kept for the 20 s cuts)


def music_path(dur):
    return MUSIC_WAV if abs(dur - 20.0) < 1e-6 else KIT_DIR / f"music_bed_norm_{dur:g}s.wav"


def build_music(dur):
    """normalised music bed of exactly `dur` seconds. 20 s = the bed as delivered. Longer = phrase-aligned loop from
    shared.json music.extend[<dur>]: drop lead_trim_s of the silent lead-in, play to loop_from_s, equal-power
    crossfade (xfade_s) back to loop_to_s, play to the end (the original resolve lands on the last frame)."""
    m = SHARED["music"]
    src = rp(m["src"])
    out = music_path(dur)
    ext = m.get("extend", {}).get(f"{dur:g}")
    stage = KIT_DIR / f"_music_stage_{dur:g}s.wav"
    if ext:
        sr = 48000
        raw = run_bytes(["ffmpeg", "-v", "error", "-i", str(src), "-f", "f32le", "-ac", "2", "-ar", str(sr), "-"])
        x = np.frombuffer(raw, np.float32).reshape(-1, 2)
        cf = int(ext["xfade_s"] * sr)
        a0, a1, b0 = int(ext["lead_trim_s"] * sr), int(ext["loop_from_s"] * sr), int(ext["loop_to_s"] * sr)
        head = x[a0:a1 + cf // 2].copy(); tail = x[b0 - cf // 2:].copy()
        tt = np.linspace(0, 1, cf)[:, None]
        mix = head[-cf:] * np.cos(tt * np.pi / 2) + tail[:cf] * np.sin(tt * np.pi / 2)
        y = np.concatenate([head[:-cf], mix, tail[cf:]])[: int(round(dur * sr))]
        if len(y) < int(round(dur * sr)):
            raise RuntimeError(f"music extension too short: {len(y) / sr:.3f}s < {dur}s")
        p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(sr), "-i", "-", "-c:a", "pcm_f32le", str(stage)],
                           input=y.astype(np.float32).tobytes())
        src_in = stage
    elif abs(dur - 20.0) < 1e-6:
        src_in = src
    else:
        raise RuntimeError(f"no music extension defined for {dur:g}s (shared.json music.extend)")
    p1 = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(src_in), "-t", f"{dur}", "-af",
                         f"loudnorm=I={m['target_I']}:TP={m['target_TP']}:LRA={m['target_LRA']}:print_format=json", "-f", "null", "-"],
                        capture_output=True, text=True)
    meas = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S).group(0))
    af = (f"loudnorm=I={m['target_I']}:TP={m['target_TP']}:LRA={m['target_LRA']}:measured_I={meas['input_i']}:"
          f"measured_TP={meas['input_tp']}:measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:"
          f"offset={meas['target_offset']}:linear=true:print_format=summary,"
          f"aresample=48000,afade=t=out:st={dur - m['fade_out_s']}:d={m['fade_out_s']}")
    run(["ffmpeg", "-v", "error", "-y", "-i", str(src_in), "-t", f"{dur}", "-af", af, "-ar", "48000", "-ac", "2",
         "-c:a", "pcm_s16le", str(out)])
    if stage.exists():
        stage.unlink()
    print("music:", out.name, "first-pass", meas["input_i"], "LUFS", meas["input_tp"], "dBTP")
    return out, meas


def run_bytes(cmd):
    return subprocess.run(cmd, check=True, capture_output=True).stdout


def rp(p):
    """repo-relative path -> absolute"""
    p = Path(p)
    return p if p.is_absolute() else ROOT / p


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def fr(t):
    """seconds -> frame index at the output fps (nearest frame)"""
    return int(round(t * FPS))


def lerp(a, b, u):
    return a + (b - a) * u


def ease(u, kind):
    u = min(max(u, 0.0), 1.0)
    if kind == "linear":
        return u
    if kind == "smooth":   # 70 % smoothstep + 30 % linear: soft start, still moving on the last frame
        return 0.7 * (u * u * (3 - 2 * u)) + 0.3 * u
    if kind == "out":
        return 1 - (1 - u) ** 2 * 0.75 - (1 - u) * 0.25
    raise ValueError(kind)


def interp_keys(keys, t, field, default=None):
    ks = [k for k in keys if field in k]
    if not ks:
        return default
    if t <= ks[0]["t"]:
        return ks[0][field]
    for a, b in zip(ks, ks[1:]):
        if a["t"] <= t <= b["t"]:
            u = (t - a["t"]) / (b["t"] - a["t"]) if b["t"] > a["t"] else 1.0
            return lerp(a[field], b[field], u)
    return ks[-1][field]


# ---------------------------------------------------------------- text helpers
_fonts = {}


def font(path, size, index=0):
    key = (path, size, index)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, size, index=index)
    return _fonts[key]


def text_block(lines, size, center_y, fnt_path=None, outline=None, shadow=None):
    """House caption style: white Arial Bold, black outline outside the glyph, soft shadow.
    Returns (RGBA layer W x H, bbox of opaque pixels)."""
    cs = SHARED["caption"]
    fnt = font(fnt_path or cs["font"], size)
    outline = cs["outline_px"] if outline is None else outline
    shadow = cs["shadow"] if shadow is None else shadow
    lh = size * cs["line_height"]
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    top = center_y - lh * len(lines) / 2
    for i, ln in enumerate(lines):
        y = top + i * lh + lh / 2
        d.text((W / 2, y), ln, font=fnt, fill=(255, 255, 255, 255), anchor="mm",
               stroke_width=outline, stroke_fill=(0, 0, 0, 255))
    if shadow:
        a = layer.getchannel("A").point(lambda v: int(v * shadow["opacity"]))
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sh.putalpha(a)
        sh = sh.filter(ImageFilter.GaussianBlur(shadow["blur"]))
        sh = sh.transform((W, H), Image.AFFINE, (1, 0, -shadow["dx"], 0, 1, -shadow["dy"]))
        sh.alpha_composite(layer)
        layer = sh
    bbox = layer.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
    return layer, bbox


def tag_layer(text):
    tg = SHARED["tag"]
    fnt = font(tg["font"], tg["size"])
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x, y = tg["x"], tg["y"]
    bb = d.textbbox((x, y), text, font=fnt)
    d.rounded_rectangle((bb[0] - 10, bb[1] - 8, bb[2] + 10, bb[3] + 8), 8, fill=(180, 20, 20, 200))
    d.text((x, y), text, font=fnt, fill=(255, 255, 255, 255))
    return layer


# ---------------------------------------------------------------- overlays
class Overlay:
    """A 2D layer placed in SOURCE pixel space of its segment (so it rides the segment's post move).
    spec: image | text, keys [{t, cx, cy, w, rot?, blur?, opacity?}], sy, sway, shadow, cord."""

    def __init__(self, spec):
        self.spec = spec
        if "image" in spec:
            im = Image.open(rp(spec["image"])).convert("RGBA")
            bb = im.getchannel("A").getbbox()
            im = im.crop(bb)
        else:  # text sprite (e.g. DECORATIONS marker lettering)
            ts = spec["text"]
            fnt = font(ts.get("font", "/System/Library/Fonts/MarkerFelt.ttc"), ts.get("px", 200), ts.get("index", 1))
            d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
            bb = d0.textbbox((0, 0), ts["s"], font=fnt)
            im = Image.new("RGBA", (bb[2] - bb[0] + 20, bb[3] - bb[1] + 20), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((10 - bb[0], 10 - bb[1]), ts["s"], font=fnt, fill=tuple(ts.get("rgba", [30, 28, 26, 235])))
        self.base = im
        self.keys = spec["keys"]
        self._cache = {}

    def sprite(self, wpx, hpx):
        key = (wpx, hpx)
        if key not in self._cache:
            if len(self._cache) > 6:
                self._cache.clear()
            self._cache[key] = self.base.resize((wpx, hpx), Image.LANCZOS)
        return self._cache[key]

    def solid(self):
        """closed, hole-filled silhouette of the sprite (low res, L) -- used to build erase masks"""
        if not hasattr(self, "_solid"):
            a = self.base.getchannel("A")
            k = 320 / max(a.size)
            sm = (np.array(a.resize((max(2, round(a.width * k)), max(2, round(a.height * k))))) > 20).astype(np.uint8) * 255
            pad = 40
            sm = cv2.copyMakeBorder(sm, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=0)
            r = max(1, int(self.spec.get("erase", {}).get("close", 0.08) * sm.shape[1]))
            sm = cv2.morphologyEx(sm, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
            ff = sm.copy(); cv2.floodFill(ff, None, (0, 0), 255)
            sm = sm | cv2.bitwise_not(ff)
            self._solid = Image.fromarray(sm[pad:-pad, pad:-pad])
        return self._solid

    def erase_mask(self, t, size):
        """L mask (source pixels) of the GENERATED ornament to remove before this overlay is drawn.
        spec.erase: {scale, grow, close, dy, rects:[[x0,y0,x1,y1]], rel_rects:[[fx0,fy0,fx1,fy1]] (fractions of the placed bbox)}"""
        er = self.spec.get("erase")
        if not er:
            return None
        cx = interp_keys(self.keys, t, "cx"); cy = interp_keys(self.keys, t, "cy"); w = interp_keys(self.keys, t, "w")
        sy = self.spec.get("sy", 1.0)
        h = w * self.base.height / self.base.width * sy
        sc = er.get("scale", 1.0)
        mw, mh = max(2, round(w * sc)), max(2, round(h * sc))
        m = Image.new("L", size, 0)
        m.paste(self.solid().resize((mw, mh)), (round(cx - mw / 2), round(cy + er.get("dy", 0) - mh / 2)))
        d = ImageDraw.Draw(m)
        x0, y0 = cx - w / 2, cy - h / 2
        for fx0, fy0, fx1, fy1 in er.get("rel_rects", []):
            d.rectangle((x0 + fx0 * w, y0 + fy0 * h, x0 + fx1 * w, y0 + fy1 * h), fill=255)
        for r in er.get("rects", []):
            d.rectangle(tuple(r), fill=255)
        arr = (np.array(m) > 127).astype(np.uint8) * 255
        g = int(er.get("grow", 6))
        if g > 0:
            arr = cv2.dilate(arr, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * g + 1, 2 * g + 1)))
        return arr

    def draw(self, frame, t, s, sx0, sy0):
        sp = self.spec
        cx = interp_keys(self.keys, t, "cx"); cy = interp_keys(self.keys, t, "cy"); w = interp_keys(self.keys, t, "w")
        rot = interp_keys(self.keys, t, "rot", 0.0)
        blur = interp_keys(self.keys, t, "blur", 0.0)
        opacity = interp_keys(self.keys, t, "opacity", 1.0)
        if opacity <= 0:
            return
        sy = sp.get("sy", 1.0)
        wpx = max(2, int(round(w * s)))
        hpx = max(2, int(round(w * s * self.base.height / self.base.width * sy)))
        spr = self.sprite(wpx, hpx)
        if blur > 0.05:
            spr = spr.filter(ImageFilter.GaussianBlur(blur))
        if opacity < 1:
            spr = spr.copy(); spr.putalpha(spr.getchannel("A").point(lambda v: int(v * opacity)))
        # output position of the sprite's top-centre pivot
        ox = (cx - sx0) * s
        oy = (cy - sy0) * s - hpx / 2
        sw = sp.get("sway")
        if sw and t >= sw.get("t0", 0):
            tt = t - sw.get("t0", 0)
            rot += sw["amp"] * math.exp(-tt / sw.get("damp", 1.5)) * math.sin(2 * math.pi * tt / sw.get("period", 1.4))
        canvas = Image.new("RGBA", (wpx, 2 * hpx), (0, 0, 0, 0))
        canvas.paste(spr, (0, hpx))
        if abs(rot) > 0.01:
            canvas = canvas.rotate(rot, resample=Image.BICUBIC, center=(wpx / 2, hpx))
        px, py = int(round(ox - wpx / 2)), int(round(oy - hpx))
        cd = sp.get("cord")
        if cd:
            d = ImageDraw.Draw(frame)
            d.line([(ox, oy - cd["len"] * s), (ox, oy + cd.get("into", 6) * s)], fill=tuple(cd.get("rgb", [196, 158, 72])),
                   width=cd.get("width", 2))
        shd = sp.get("shadow")
        if shd:
            a = canvas.getchannel("A").point(lambda v: int(v * shd["opacity"]))
            sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); sh.putalpha(a)
            sh = sh.filter(ImageFilter.GaussianBlur(shd["blur"]))
            _paste(frame, sh, px + shd["dx"], py + shd["dy"])
        _paste(frame, canvas, px, py)


def _paste(frame, im, x, y):
    """alpha_composite that tolerates negative / off-frame positions"""
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(frame.width, x + im.width), min(frame.height, y + im.height)
    if x1 <= x0 or y1 <= y0:
        return
    frame.alpha_composite(im.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))


# ---------------------------------------------------------------- segments
def probe_fps(path):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate,width,height",
             "-of", "json", str(path)])
    st = json.loads(r.stdout)["streams"][0]
    a, b = st["r_frame_rate"].split("/")
    return float(a) / float(b), st["width"], st["height"]


def decode_frames(path, idxs):
    """decode the given source frame indices (sorted unique) -> dict idx -> PIL RGB"""
    want = sorted(set(idxs))
    lo, hi = want[0], want[-1]
    _, w, h = probe_fps(path)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"select=between(n\\,{lo}\\,{hi})",
                          "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    out, n, sz = {}, lo, w * h * 3
    wantset = set(want)
    while True:
        buf = p.stdout.read(sz)
        if len(buf) < sz:
            break
        if n in wantset:
            out[n] = Image.frombuffer("RGB", (w, h), buf, "raw", "RGB", 0, 1).copy()
        n += 1
    p.wait()
    missing = wantset - set(out)
    if missing:
        raise RuntimeError(f"{path}: frames {sorted(missing)[:5]}… not decoded (clip has {n} frames)")
    return out


def apply_patches(im, patches):
    """clone patches in source pixels: {"from":[x0,y0,x1,y1], "to":[x,y], "feather":px}. Used to hide generated
    artefacts (e.g. a generated figure peeking from behind the real render) with nearby clean texture."""
    if not patches:
        return im
    im = im.copy()
    for p in patches:
        x0, y0, x1, y1 = p["from"]
        src = im.crop((x0, y0, x1, y1))
        f = p.get("feather", 20)
        w, h = src.size
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rectangle((f, f, w - f, h - f), fill=255)
        m = m.filter(ImageFilter.GaussianBlur(f / 2))
        im.paste(src, tuple(p["to"]), m)
    return im


def inpaint(im, mask, radius=7, work_scale=1.0):
    """remove masked pixels by OpenCV Telea inpainting (optionally at reduced resolution for big holes)"""
    a = np.array(im.convert("RGB"))
    if work_scale < 1.0:
        h, w = mask.shape
        ws = (max(2, round(w * work_scale)), max(2, round(h * work_scale)))
        small = cv2.inpaint(cv2.resize(a, ws, interpolation=cv2.INTER_AREA), (cv2.resize(mask, ws) > 0).astype(np.uint8) * 255,
                            radius, cv2.INPAINT_TELEA)
        fill = cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC)
        a = np.where(mask[..., None] > 0, fill, a)
    else:
        a = cv2.inpaint(a, mask, radius, cv2.INPAINT_TELEA)
    return Image.fromarray(a)


class Segment:
    def __init__(self, sid, spec, nframes):
        self.id, self.spec, self.n = sid, spec, nframes
        self.type = spec["type"]
        self.frames = None
        self.overlays = [Overlay(o) for o in spec.get("overlays", [])]
        self.tag = tag_layer(spec["tag"]) if spec.get("tag") else None
        self.src_size = None

    def load(self):
        sp, t = self.spec, self.type
        if t == "clip" or t == "endcard":
            path = Path(sp["_endcard_path"]) if t == "endcard" else rp(sp["src"])
            sfps, w, h = probe_fps(path)
            self.src_size = (w, h)
            in_s, speed = sp.get("in_s", 0.0), sp.get("speed", 1.0)
            if speed < 0.8 - 1e-9:
                raise RuntimeError(f"segment {self.id}: speed {speed} below the 0.80x floor (owner ruling)")
            pos = [(in_s + i * speed / FPS) * sfps for i in range(self.n)]
            if sp.get("reverse"):
                pos = pos[::-1]
            blend = speed < 1.0 and sp.get("interp", "repeat") == "blend"   # 2026-11-26: default repeat; blending ghosted moving hands (HAND-AUDIT)
            if blend:   # slow motion: blend the two neighbouring source frames (no repeat-frame stutter)
                pairs = [(int(math.floor(q + 1e-6)), q - math.floor(q + 1e-6)) for q in pos]
            else:
                pairs = [(int(round(q)), 0.0) for q in pos]
            need = sorted({a for a, _ in pairs} | {a + 1 for a, f in pairs if f > 0.02})
            if sp.get("out_s") is not None:
                last = max(need) / sfps
                if last > sp["out_s"] + 0.5 / sfps:
                    raise RuntimeError(f"segment {self.id}: needs source up to {last:.3f}s, past its 07 out point {sp['out_s']}s")
            self.idx = [a for a, _ in pairs]
            fr_ = decode_frames(path, need)
            self.frames = [fr_[a] if f <= 0.02 else Image.blend(fr_[a], fr_[a + 1], f) for a, f in pairs]
        elif t == "still":
            im = Image.open(rp(sp["src"])).convert("RGB")
            self.frames = im
            self.src_size = im.size
        elif t == "slate":
            self.src_size = (W, H)
        else:
            raise ValueError(t)

    def unload(self):
        self.frames = None

    def base(self, i):
        if self.type in ("clip", "endcard"):
            return apply_patches(self.frames[i], self.spec.get("patches"))
        if self.type == "still":
            if not hasattr(self, "_patched"):
                self._patched = apply_patches(self.frames, self.spec.get("patches"))
            return self._patched
        im = Image.new("RGB", (W, H), (28, 28, 30))
        d = ImageDraw.Draw(im)
        d.text((W / 2, H / 2), self.spec.get("label", "SLATE"), font=font(SHARED["caption"]["font"], 60), fill=(230, 230, 230), anchor="mm")
        return im

    def transform(self, i):
        """returns (s, sx0, sy0): output = (src - (sx0,sy0)) * s"""
        sw, sh = self.src_size
        cover = max(W / sw, H / sh)
        mv = self.spec.get("move") or {}
        u = ease(i / max(1, self.n - 1), mv.get("ease", "smooth"))
        z = mv.get("zoom", [1.0, 1.0])
        s = cover * lerp(z[0], z[1], u)
        src = mv.get("src", [sw / 2, sh / 2])
        if isinstance(src[0], (list, tuple)):
            px, py = lerp(src[0][0], src[1][0], u), lerp(src[0][1], src[1][1], u)
        else:
            px, py = src
        out = mv.get("out", [W / 2, H / 2])
        if isinstance(out[0], (list, tuple)):
            qx, qy = lerp(out[0][0], out[1][0], u), lerp(out[0][1], out[1][1], u)
        else:
            qx, qy = out
        sx0, sy0 = px - qx / s, py - qy / s
        sx0 = min(max(sx0, 0.0), sw - W / s)
        sy0 = min(max(sy0, 0.0), sh - H / s)
        return s, sx0, sy0

    def render(self, i):
        t = i / FPS
        base = self.base(i)
        masks = [m for m in (ov.erase_mask(t, base.size) for ov in self.overlays) if m is not None]
        if masks:
            mask = masks[0]
            for m in masks[1:]:
                mask = np.maximum(mask, m)
            key = hashlib.md5(mask.tobytes()).hexdigest()
            if self.type == "still" and getattr(self, "_erase_key", None) == key:
                base = self._erased
            else:
                er = next(ov.spec["erase"] for ov in self.overlays if ov.spec.get("erase"))
                base = inpaint(base, mask, er.get("radius", 7), er.get("work_scale", 1.0))
                if self.type == "still":
                    self._erase_key, self._erased = key, base
        if self.spec.get("plate_blur"):      # soft background plate (e.g. B5 palm behind the real render)
            if getattr(self, "_blur_src", None) is not base:
                self._blur_src, self._blur_out = base, base.filter(ImageFilter.GaussianBlur(self.spec["plate_blur"]))
            base = self._blur_out
        no_ov = os.environ.get("ROUGH_NO_OVERLAY") == "1"     # debug: show the cleaned plate only
        s, sx0, sy0 = self.transform(i)
        if base.size == (W, H) and abs(s - 1) < 1e-9 and sx0 == 0 and sy0 == 0:
            frame = base.convert("RGBA")
        else:
            frame = base.transform((W, H), Image.AFFINE, (1 / s, 0, sx0, 0, 1 / s, sy0), resample=Image.BICUBIC).convert("RGBA")
        for ov in self.overlays:
            if not (no_ov and ov.spec.get("erase")):
                ov.draw(frame, t, s, sx0, sy0)
        if self.tag is not None:
            frame.alpha_composite(self.tag)
        return frame


# ---------------------------------------------------------------- recipe
def set_duration(seconds):
    """2026-11-26: the ad length comes from the recipe (duration_s, default 25.0)."""
    global NFR
    NFR = round(seconds * FPS)


def load_recipe(path):
    path = Path(path).resolve()
    r = json.loads(path.read_text())
    r["_path"] = path
    r.setdefault("duration_s", DEFAULT_DURATION_S)
    set_duration(r["duration_s"])
    arms = {}
    for arm in r["arms"]:
        tl = arm["timeline"] + r["body_timeline"]
        caps = arm["captions"] + r["body_captions"]
        tl = [dict(e, f0=fr(e["start_s"]), f1=fr(e["end_s"])) for e in tl]
        for a, b in zip(tl, tl[1:]):
            if a["f1"] != b["f0"]:
                raise ValueError(f"arm {arm['id']}: gap/overlap between {a['seg']} and {b['seg']}")
        if tl[0]["f0"] != 0 or tl[-1]["f1"] != NFR:
            raise ValueError(f"arm {arm['id']}: timeline must cover 0..{NFR} frames")
        caps = [dict(c, f0=fr(c["start_s"]), f1=fr(c["end_s"])) for c in caps]
        arms[arm["id"]] = dict(arm, tl=tl, caps=caps)
    r["_arms"] = arms
    return r


def out_name(r, arm):
    return OUT_DIR / f"{arm['ad_key']}_916_{r.get('version', 'rough')}.mp4"


def seg_lengths(r):
    n = {}
    for arm in r["_arms"].values():
        for e in arm["tl"]:
            L = e["f1"] - e["f0"]
            if n.setdefault(e["seg"], L) != L:
                raise ValueError(f"segment {e['seg']} used with different lengths across arms")
    return n


def cap_key(c):
    """layer key of a caption card. A card may carry its own "zone_center_y" (per-card placement, MJ4U-003
    2026-12-03); cards without one keep the old (lines, size) key and render at the recipe band, as before."""
    k = (tuple(c["lines"]), c.get("size", SHARED["caption"]["size"]))
    return k + (c["zone_center_y"],) if c.get("zone_center_y") is not None else k


def caption_layers(r):
    band0 = r.get("band_center_y", 380)
    layers, report = {}, {}
    for arm in r["_arms"].values():
        for c in arm["caps"]:
            key = cap_key(c)
            if key in layers:
                continue
            band = key[2] if len(key) > 2 else band0
            box = r.get("caption_box", SHARED["caption"].get("box"))
            if box:   # owner ruling 2026-11-26: white text on a semi-transparent rounded box
                px, py = box.get("pad_x", 30), box.get("pad_y", 18)
                sx = SHARED["caption"]["safe_x"]
                size = key[1]
                while True:   # shrink this card (min 70) until the box fits the side safe zone
                    lay, bb = text_block(c["lines"], size, band, outline=box.get("outline_px", 0), shadow=False)
                    if (bb[2] - bb[0]) + 2 * px <= sx[1] - sx[0] or size <= 70:
                        break
                    size -= 2
                bx = (bb[0] - px, bb[1] - py, bb[2] + px, bb[3] + py)
                key_size = size
                under = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(under).rounded_rectangle(bx, radius=box.get("radius", 22),
                                                         fill=(0, 0, 0, int(255 * box.get("opacity", 0.5))))
                under.alpha_composite(lay)
                lay, bb = under, bx
            else:
                lay, bb = text_block(c["lines"], key[1], band)
                key_size = key[1]
            sx, sy = SHARED["caption"]["safe_x"], SHARED["caption"]["safe_y"]
            ok = bb[0] >= sx[0] and bb[2] <= sx[1] and bb[1] >= sy[0] and bb[3] <= sy[1]
            layers[key] = lay
            rk = " / ".join(c["lines"]) + (f" @y{key[2]}" if len(key) > 2 else "")
            report[rk] = {"bbox": bb, "size": key_size, "inside_safe": ok}
    return layers, report


def build(recipe_path, arms_sel=None, frames_sel=None, preview_dir=None):
    r = load_recipe(recipe_path)
    arms = [a for k, a in r["_arms"].items() if not arms_sel or k in arms_sel]
    lens = seg_lengths(r)
    segs = {sid: Segment(sid, r["segments"][sid], lens[sid]) for sid in lens if any(e["seg"] == sid for a in arms for e in a["tl"])}
    caps, caprep = caption_layers(r)
    last_use = {}
    for a in arms:
        for e in a["tl"]:
            last_use[e["seg"]] = max(last_use.get(e["seg"], -1), e["f1"] - 1)
    music = music_path(NFR / FPS)
    if not music.exists():
        KIT_DIR.mkdir(parents=True, exist_ok=True)
        build_music(NFR / FPS)
    for sid, seg in segs.items():
        if seg.type == "endcard":
            er = (r.get("endcard") or {}).get("render")
            if not er:
                sys.exit("2026-11-26 rule: the end card is per concept -- set \"endcard\": {\"render\": \"<concept render.png>\"} in the recipe")
            seg.spec["_endcard_path"] = str(build_endcard(er))

    procs = {}
    if preview_dir is None:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        for a in arms:
            keyf = sorted({e["f0"] for e in a["tl"]} | {c["f0"] for c in a["caps"]} | {c["f1"] for c in a["caps"]} | set(r.get("force_key_frames", [])))
            enc = SHARED["encode"]
            cmd = ["ffmpeg", "-v", "error", "-y",
                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                   "-i", str(music),
                   "-map", "0:v", "-map", "1:a",
                   "-c:v", "libx264", "-preset", enc["preset"], "-qp", str(enc["qp"]), "-profile:v", "high",
                   "-pix_fmt", "yuv420p", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                   "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv",
                   "-x264-params", f"keyint={enc['gop']}:min-keyint={enc['gop']}:scenecut=0:open-gop=0:bframes=0",
                   "-force_key_frames", "expr:" + "+".join(f"eq(n,{k})" for k in keyf if k < NFR),
                   "-c:a", "aac", "-b:a", enc["audio_bitrate"], "-ar", str(enc["audio_rate"]), "-ac", "2",
                   "-frames:v", str(NFR), "-t", f"{NFR / FPS:.3f}",
                   "-use_editlist", "0", "-movflags", "+faststart", str(out_name(r, a))]
            procs[a["id"]] = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    frame_range = range(NFR) if frames_sel is None else frames_sel
    seg_cache = {}
    for n in frame_range:
        groups = {}
        for a in arms:
            e = next(e for e in a["tl"] if e["f0"] <= n < e["f1"])
            act = tuple(sorted(cap_key(c) for c in a["caps"] if c["f0"] <= n < c["f1"]))
            groups.setdefault((e["seg"], n - e["f0"], act), []).append(a)
        for (sid, li, act), garms in groups.items():
            seg = segs[sid]
            if seg.frames is None and seg.type != "slate":
                seg.load()
            ck = (sid, li)
            if ck not in seg_cache:
                seg_cache = {ck: seg.render(li)}
            frame = seg_cache[ck].copy()
            for key in act:
                frame.alpha_composite(caps[key])
            rgb = frame.convert("RGB")
            for a in garms:
                if preview_dir is not None:
                    rgb.save(Path(preview_dir) / f"{r['concept']}_{a['id']}_f{n:03d}.jpg", quality=90)
                else:
                    procs[a["id"]].stdin.write(rgb.tobytes())
        for sid, lu in last_use.items():
            if lu <= n and segs[sid].frames is not None:
                segs[sid].unload()
        if n % 48 == 0:
            print(f"  frame {n}/{NFR}", flush=True)
    for k, p in procs.items():
        p.stdin.close()
        if p.wait() != 0:
            sys.exit(f"encoder for arm {k} failed")
        print("wrote", out_name(r, r["_arms"][k]))
    (r["_path"].parent / "rough-captions-layout.json").write_text(json.dumps(caprep, indent=1))


# ---------------------------------------------------------------- shared assets
def build_shared():
    KIT_DIR.mkdir(parents=True, exist_ok=True)
    m = SHARED["music"]
    src = rp(m["src"])
    _, meas = build_music(20.0)
    for d in m.get("extend", {}):
        build_music(float(d))
    clean_hero()
    print("end card: per concept since 2026-11-26 (built by `build` from recipe endcard.render); hero clean plate cached")
    (KIT_DIR / "shared-hashes.json").write_text(json.dumps({
        "music_src_sha256": sha256(src), "music_wav_sha256": sha256(MUSIC_WAV),
        **{f"music_wav_{d}s_sha256": sha256(music_path(float(d))) for d in m.get("extend", {})},
        "endcard_plate_sha256": sha256(rp(SHARED["endcard"]["plate"])), "logo_sha256": sha256(rp(SHARED["endcard"]["logo"])),
        "loudnorm_first_pass": meas}, indent=1))


# ---------------------------------------------------------------- per-concept end card (2026-11-26)
ENDCARD_VERSION = "pc2"


def endcard_path(render_rel):
    ec = SHARED["endcard"]
    key = hashlib.sha256((sha256(rp(render_rel)) + json.dumps(ec, sort_keys=True) + ENDCARD_VERSION).encode()).hexdigest()[:10]
    return KIT_DIR / f"endcard_{Path(render_rel).stem}_{key}_{W}x{H}_{FPS}fps.mkv"


def soft_fill(im, mask, work_px=512):
    """fill a large hole with a smooth defocused field: multi-scale normalised convolution of the surroundings
    (coarse sigma first, refined toward the hole edge). Reads as out-of-focus background, never as a copy of the
    removed object."""
    a = np.array(im.convert("RGB")).astype(np.float32)
    h, w = mask.shape
    k = work_px / max(h, w)
    ws = (round(w * k), round(h * k))
    sa = cv2.resize(a, ws, interpolation=cv2.INTER_AREA)
    sm = (cv2.resize(mask, ws) > 0).astype(np.float32)
    keep = 1 - sm
    fill = None
    for sig in (work_px / 3, work_px / 6, work_px / 12, work_px / 24):
        num = cv2.GaussianBlur(sa * keep[..., None], (0, 0), sig)
        den = cv2.GaussianBlur(keep, (0, 0), sig)[..., None]
        f = num / np.maximum(den, 1e-4)
        conf = np.clip(den * 4, 0, 1)
        fill = f if fill is None else fill * (1 - conf) + f * conf
    out_s = sa * keep[..., None] + fill * sm[..., None]
    full = cv2.resize(out_s, (w, h), interpolation=cv2.INTER_CUBIC)
    feather = cv2.GaussianBlur(mask.astype(np.float32) / 255, (0, 0), 6)[..., None]
    res = a * (1 - feather) + full * feather
    return Image.fromarray(np.clip(res, 0, 255).astype(np.uint8))


def clean_hero():
    """hero tree photo with its ornament (+ tab + cord) removed and the rest blurred into bokeh. Cached in _kit/."""
    ec = SHARED["endcard"]; hc = ec["hero_clean"]
    out = KIT_DIR / "endcard_hero_clean.png"
    if out.exists():
        return Image.open(out).convert("RGB")
    plate = Image.open(rp(ec["plate"])).convert("RGB")
    mr = Image.open(rp(hc["mask_render"])).convert("RGBA"); mr = mr.crop(mr.getchannel("A").getbbox())
    mh = round(hc["mask_w"] * mr.height / mr.width)
    m = Image.new("L", plate.size, 0)
    m.paste(mr.getchannel("A").resize((hc["mask_w"], mh)).point(lambda v: 255 if v > 20 else 0), (hc["mask_x"], hc["mask_y"]))
    d = ImageDraw.Draw(m)
    for r in hc["mask_rects"]:
        d.rectangle(tuple(r), fill=255)
    arr = cv2.dilate(np.array(m), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * hc["mask_grow"] + 1,) * 2))
    cleaned = soft_fill(plate, arr, hc["work_px"])
    cleaned = cleaned.filter(ImageFilter.GaussianBlur(hc["blur"]))
    cleaned = Image.blend(cleaned, Image.new("RGB", cleaned.size, (0, 0, 0)), hc["dim"])
    KIT_DIR.mkdir(parents=True, exist_ok=True)
    cleaned.save(out)
    return cleaned


def build_endcard(render_rel):
    """End card for ONE concept: cleaned hero tree (bokeh) + the concept render hanging sharp on a gold cord,
    slow push-in, "Personalize yours" + logo. Same text/logo/timing in every ad; only the ornament differs."""
    ec = SHARED["endcard"]; hg = ec["hang"]
    out = endcard_path(render_rel)
    if out.exists():
        return out
    n = fr(ec.get("dur_s", 2.5))
    bg = clean_hero()
    pw, ph = bg.size
    cover = max(W / pw, H / ph)
    rend = Image.open(rp(render_rel)).convert("RGBA"); rend = rend.crop(rend.getchannel("A").getbbox())
    txt, _ = text_block([ec["text"]], ec["text_size"], ec["text_center_y"])
    logo = Image.open(rp(ec["logo"])).convert("RGBA")
    lh = round(logo.height * ec["logo_w"] / logo.width)
    logo = logo.resize((ec["logo_w"], lh), Image.LANCZOS)
    pill = ec["logo_pill"]
    lock = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lx, ly = (W - ec["logo_w"]) // 2, round(ec["logo_center_y"] - lh / 2)
    ImageDraw.Draw(lock).rounded_rectangle((lx - pill["pad_x"], ly - pill["pad_y"], lx + ec["logo_w"] + pill["pad_x"], ly + lh + pill["pad_y"]),
                                           pill["radius"], fill=tuple(pill["rgba"]))
    lock.alpha_composite(logo, (lx, ly))
    ax, ay = hg["anchor_out"]
    hole_fx, hole_fy = hg["hole_frac"]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "ffv1", "-pix_fmt", "rgb24", str(out)], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        u = ease(i / max(1, n - 1), "smooth")
        z = lerp(*hg["zoom"], u)
        sb = cover * z
        # background: zoom about the anchor point
        bx0 = min(max(pw / 2 - ax / sb, 0.0), pw - W / sb)
        by0 = min(max(ph / 2 - ay / sb, 0.0), ph - H / sb)
        f = bg.transform((W, H), Image.AFFINE, (1 / sb, 0, bx0, 0, 1 / sb, by0), resample=Image.BICUBIC).convert("RGBA")
        rw = hg["render_w"] * z
        rh = rw * rend.height / rend.width
        top = ay + (hg["tab_top_y"] - ay) * z
        hx, hy = ax + (rw * (hole_fx - 0.5)), top + rh * hole_fy
        spr = rend.resize((round(rw), round(rh)), Image.LANCZOS)
        ang = hg["sway_amp"] * math.sin(2 * math.pi * t / hg["sway_period"])
        # canvas centred on the hole so rotation pivots there
        cw, chh = round(rw * 2), round(rh * 2)
        can = Image.new("RGBA", (cw, chh), (0, 0, 0, 0))
        can.paste(spr, (round(cw / 2 - rw * hole_fx), round(chh / 2 - rh * hole_fy)))
        can = can.rotate(ang, resample=Image.BICUBIC, center=(cw / 2, chh / 2))
        px, py = round(hx - cw / 2), round(hy - chh / 2)
        sh = hg["shadow"]
        sa = can.getchannel("A").point(lambda v: int(v * sh["opacity"]))
        shl = Image.new("RGBA", can.size, (0, 0, 0, 0)); shl.putalpha(sa); shl = shl.filter(ImageFilter.GaussianBlur(sh["blur"]))
        _paste(f, shl, px + sh["dx"], py + sh["dy"])
        dr = ImageDraw.Draw(f)
        cy0 = hg.get("cord_top_y", -10)   # 2026-11-26: start below the logo pill so the cord never crosses the text
        dr.line([(hx, cy0), (hx, hy)], fill=tuple(hg["cord_rgb"]), width=hg["cord_w"])
        dr.line([(hx + 1, cy0), (hx + 1, hy)], fill=tuple(min(255, c + 40) for c in hg["cord_rgb"]), width=1)
        _paste(f, can, px, py)
        f.alpha_composite(lock)
        f.alpha_composite(txt)
        p.stdin.write(f.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    print("end card:", out.name, n, "frames")
    return out


# ---------------------------------------------------------------- self-check
def measure(path):
    path = str(path)
    pr = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-count_frames", "-of", "json", path]).stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    a = next(s for s in pr["streams"] if s["codec_type"] == "audio")
    eb = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:a", "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    I = float(re.search(r"I:\s+(-?[\d.]+) LUFS", eb).group(1))
    TP = float(re.search(r"True peak:\s+Peak:\s+(-?[\d.inf]+) dBFS", eb, re.S).group(1))
    bd = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:v", "-vf",
                         "blackdetect=d=0.05:pix_th=0.08,freezedetect=n=-60dB:d=0.5", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", bd)
    freezes = re.findall(r"freeze_start: ([\d.]+).*?freeze_end: ([\d.]+)", bd, re.S)
    sc = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-map", "0:v", "-vf", "scdet=threshold=12", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    cuts = [round(float(x) * FPS) for x in re.findall(r"lavfi.scd.time: ([\d.]+)", sc)]
    with open(path, "rb") as f:
        data = f.read()
    return {
        "file": path, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
        "video": {"codec": v["codec_name"], "profile": v.get("profile"), "w": v["width"], "h": v["height"], "pix_fmt": v["pix_fmt"],
                  "r_frame_rate": v["r_frame_rate"], "avg_frame_rate": v["avg_frame_rate"], "frames": int(v["nb_read_frames"]),
                  "sar": v.get("sample_aspect_ratio", "1:1"), "field_order": v.get("field_order", "progressive"),
                  "duration_s": float(v["duration"])},
        "audio": {"codec": a["codec_name"], "channels": a["channels"], "rate": int(a["sample_rate"]), "bit_rate": int(a.get("bit_rate", 0)),
                  "duration_s": float(a["duration"])},
        "edit_list_box": b"elst" in data,
        "loudness": {"I_LUFS": I, "true_peak_dBTP": TP},
        "black": blacks, "freeze": freezes, "scene_cuts_frames": cuts,
    }


def frame_md5s(path):
    out = run(["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:v", "-f", "framemd5", "-"]).stdout
    return [ln.split(",")[-1].strip() for ln in out.splitlines() if ln and not ln.startswith("#")]


def check(recipe_path):
    r = load_recipe(recipe_path)
    script = rp(r["script"]).read_text()
    norm = lambda s: re.sub(r"\s+", " ", s.replace("*", "")).strip()
    res = {"arms": {}, "captions_vs_script": {}, "planned_cuts": {}}
    for k, a in r["_arms"].items():
        m = measure(out_name(r, a))
        m["duration_ok"] = abs(m["video"]["frames"] - NFR) <= 1
        planned = sorted({e["f0"] for e in a["tl"]} - {0})
        m["planned_cuts"] = planned
        m["cuts_missing"] = [c for c in planned if not any(abs(c - d) <= 1 for d in m["scene_cuts_frames"])]
        m["cuts_extra"] = [d for d in m["scene_cuts_frames"] if not any(abs(c - d) <= 1 for c in planned)]
        res["arms"][k] = m
        for c in a["caps"]:
            txt = " / ".join(c["lines"])
            flat = " ".join(c["lines"])
            ok = (txt in script) or (norm(flat) in norm(script.replace(" / ", " ")))
            is_hook = any(c["lines"] == h["lines"] for h in a["captions"])
            on_s = (c["f1"] - c["f0"]) / FPS
            wps = round(len(flat.split()) / on_s, 2)
            res["captions_vs_script"][txt] = {"verbatim_in_script": ok, "on_s": c["f0"] / FPS, "off_s": c["f1"] / FPS,
                                               "words": len(flat.split()), "w_per_s": wps, "hook": is_hook,
                                               # 2026-11-26 pacing rule: >=3.5 s on screen at <=2.0 w/s (hook cards exempt)
                                               "pace_ok": True if is_hook else (on_s >= 3.5 - 0.5 / FPS and wps <= 2.0)}
    ids = list(r["_arms"])
    if len(ids) >= 2:
        md = {k: frame_md5s(out_name(r, r["_arms"][k])) for k in ids}
        a0 = ids[0]
        for k in ids[1:]:
            diff = [i for i, (x, y) in enumerate(zip(md[a0], md[k])) if x != y]
            res[f"framediff_{a0}_vs_{k}"] = {"differing_frames": len(diff), "first": diff[0] if diff else None,
                                             "last": diff[-1] if diff else None, "last_s": (diff[-1] + 1) / FPS if diff else None,
                                             "hook_window_s": r.get("hook_window_s")}
    lay = r["_path"].parent / "rough-captions-layout.json"
    if lay.exists():
        res["caption_layout"] = json.loads(lay.read_text())
    (r["_path"].parent / "rough-selfcheck.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1)[:6000])


# ---------------------------------------------------------------- contact sheets
def contact(recipe_path):
    r = load_recipe(recipe_path)
    for k, a in r["_arms"].items():
        path = out_name(r, a)
        pts = {0: "first", NFR - 1: "last"}
        for e in a["tl"][1:]:
            for d in (-1, 0, 1):
                pts.setdefault(e["f0"] + d, f"cut {e['seg']}{d:+d}" if d else f"cut->{e['seg']}")
        for c in a["caps"]:
            pts.setdefault(c["f0"], "cap on: " + c["lines"][0][:18])
            pts.setdefault(c["f1"] - 1, "cap last: " + c["lines"][0][:16])
        pts = dict(sorted((n, l) for n, l in pts.items() if 0 <= n < NFR))
        sel = "+".join(f"eq(n\\,{n})" for n in pts)
        tw, th = 270, 480
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"select={sel},scale={tw}:{th}", "-fps_mode", "passthrough",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        tiles = []
        for n, lab in pts.items():
            buf = p.stdout.read(tw * th * 3)
            im = Image.frombuffer("RGB", (tw, th), buf, "raw", "RGB", 0, 1).copy()
            cv = Image.new("RGB", (tw, th + 34), (20, 20, 20)); cv.paste(im, (0, 0))
            ImageDraw.Draw(cv).text((4, th + 4), f"f{n} {n / FPS:.2f}s {lab}", font=font(SHARED["caption"]["font"], 15), fill=(255, 230, 120))
            tiles.append(cv)
        p.wait()
        cols = 8
        rows = math.ceil(len(tiles) / cols)
        sheet = Image.new("RGB", (cols * tw, rows * (th + 34)), (0, 0, 0))
        for i, t in enumerate(tiles):
            sheet.paste(t, ((i % cols) * tw, (i // cols) * (th + 34)))
        outp = path.with_name(path.stem + "_contact.jpg")
        sheet.save(outp, quality=85)
        print("wrote", outp, len(tiles), "tiles")


# ---------------------------------------------------------------- report
def report(recipe_path):
    r = load_recipe(recipe_path)
    sc_path = r["_path"].parent / "rough-selfcheck.json"
    sc = json.loads(sc_path.read_text()) if sc_path.exists() else {}
    sh = json.loads((KIT_DIR / "shared-hashes.json").read_text())
    L = [f"# {r['concept']} · rough cut recipe (role 06) · version `{r.get('version', 'rough')}`", "",
         f"> Generated by `edit-kit/rough.py report` from `{r['_path'].name}`. Rebuild (python with Pillow + numpy, see edit-kit/README.md): `python3 marketing/facebook-ads/MJ4U-133-C0/edit-kit/rough.py build {r['_path'].relative_to(ROOT)}`.",
         f"> Tool: PIL {Image.__version__} + numpy {np.__version__} + {run(['ffmpeg', '-version']).stdout.splitlines()[0]} (macOS). Deterministic; no random input.", ""]
    L += ["## Notes", ""] + [f"- {x}" for x in r.get("notes", [])] + [""]
    L += ["## Sources", "", "| segment | type | source | sha256 (12) | in / out (s) | speed | move | overlays | tag |", "|---|---|---|---|---|---|---|---|---|"]
    seen = {}
    for sid, sp in r["segments"].items():
        src = sp.get("src") or ("_kit/endcard (shared)" if sp["type"] == "endcard" else "")
        hh = ""
        if sp.get("src"):
            seen.setdefault(sp["src"], sha256(rp(sp["src"])))
            hh = seen[sp["src"]][:12]
        mv = sp.get("move")
        mvs = f"zoom {mv.get('zoom')} src {mv.get('src')} out {mv.get('out', 'centre')} {mv.get('ease', 'smooth')}" if mv else "none (cover fit)"
        ovs = "; ".join((Path(o['image']).name if 'image' in o else f"text '{o['text']['s']}'") + f" keys={len(o['keys'])}"
                        + (" sway" if o.get('sway') else "") + (" cord" if o.get('cord') else "") for o in sp.get("overlays", []))
        L.append(f"| {sid} | {sp['type']} | `{src}` | {hh} | {sp.get('in_s', '')} / {sp.get('out_s', '')} | {sp.get('speed', 1)}{' rev' if sp.get('reverse') else ''} | {mvs} | {ovs} | {sp.get('tag', '')} |")
    for sp in r["segments"].values():
        for o in sp.get("overlays", []):
            if "image" in o and o["image"] not in seen:
                seen[o["image"]] = sha256(rp(o["image"]))
                L.append(f"| (overlay) | image | `{o['image']}` | {seen[o['image']][:12]} | | | | | |")
    L += ["", "Overlay keyframes and move parameters are exact in the JSON recipe (source pixel space of each segment).", ""]
    L += ["## Timelines (frames at 24 fps; cut points rounded to the nearest frame)", ""]
    for k, a in r["_arms"].items():
        L.append(f"**Arm {k} · `{out_name(r, a).name}`**  ")
        L.append(" → ".join(f"{e['seg']} f{e['f0']}–{e['f1']}" for e in a["tl"]))
        L.append("")
        L.append("| caption (caption sheet = locked script O1 + BRIEF hook-width ruling) | on–off (s) | size |")
        L.append("|---|---|---|")
        for c in a["caps"]:
            L.append(f"| {' / '.join(c['lines'])} | {c['f0'] / FPS:.3f}–{c['f1'] / FPS:.3f} | {c.get('size', 84)} px |")
        L.append("")
    L += ["## Shared (round-wide)", "",
          f"- Music: `{SHARED['music']['src']}` sha256 {sh['music_src_sha256'][:12]}; ad bed `{music_path(NFR / FPS).name}` ({NFR / FPS:g} s, sha256 {sha256(music_path(NFR / FPS))[:12]}), offset 0.000 s, loudnorm 2-pass linear to {SHARED['music']['target_I']} LUFS / {SHARED['music']['target_TP']} dBTP, {SHARED['music']['fade_out_s']} s anti-click fade at the end. Extension rule (if any): `{json.dumps(SHARED['music'].get('extend', {}).get(f'{NFR / FPS:g}'))}`.",
          f"- Licence: {SHARED['music']['licence']}",
          f"- End card: plate `{SHARED['endcard']['plate']}` sha256 {sh['endcard_plate_sha256'][:12]}; text \"{SHARED['endcard']['text']}\" + logo `{SHARED['endcard']['logo']}` ({sh['logo_sha256'][:12]}); render `{(r.get('endcard') or {}).get('render')}` ({sha256(rp(r['endcard']['render']))[:12] if r.get('endcard') else 'n/a'}); per-concept end card `{endcard_path(r['endcard']['render']).name if r.get('endcard') else 'n/a'}`, frames md5 {run(['ffmpeg', '-v', 'error', '-i', str(endcard_path(r['endcard']['render'])), '-f', 'md5', '-']).stdout.strip() if r.get('endcard') else 'n/a'}.",
          f"- Render: {W}x{H}, {FPS} fps CFR, H.264 high, yuv420p bt709 tv range, x264 CQP {SHARED['encode']['qp']} preset {SHARED['encode']['preset']}, GOP {SHARED['encode']['gop']} closed + forced IDR at every cut and caption change, AAC {SHARED['encode']['audio_bitrate']} 48 kHz stereo, no edit list, faststart.",
          ""]
    if sc:
        L += ["## Self-check (measured on the encoded files)", ""]
        L.append("| check | " + " | ".join(f"arm {k}" for k in sc["arms"]) + " |")
        L.append("|---|" + "---|" * len(sc["arms"]))
        rows = [("file", lambda m: Path(m["file"]).name), ("sha256 (12)", lambda m: m["sha256"][:12]),
                ("video", lambda m: f"{m['video']['codec']} {m['video']['profile']} {m['video']['w']}x{m['video']['h']} {m['video']['pix_fmt']} {m['video']['r_frame_rate']} sar {m['video']['sar']} {m['video']['field_order']}"),
                ("frames / duration", lambda m: f"{m['video']['frames']} / {m['video']['duration_s']:.3f} s (target {NFR} / {NFR / FPS:.3f})"),
                ("audio", lambda m: f"{m['audio']['codec']} {m['audio']['channels']}ch {m['audio']['rate']} Hz {m['audio']['bit_rate'] // 1000} kb/s, {m['audio']['duration_s']:.3f} s"),
                ("edit list box", lambda m: str(m["edit_list_box"])),
                ("integrated loudness", lambda m: f"{m['loudness']['I_LUFS']} LUFS"), ("true peak", lambda m: f"{m['loudness']['true_peak_dBTP']} dBTP"),
                ("black segments", lambda m: str(m["black"] or "none")), ("freeze ≥0.5 s", lambda m: str(m["freeze"] or "none")),
                ("planned cuts (frames)", lambda m: str(m["planned_cuts"])), ("detected cuts (scdet 12)", lambda m: str(m["scene_cuts_frames"])),
                ("cuts missing / extra", lambda m: f"{m['cuts_missing']} / {m['cuts_extra']}")]
        for name, fn in rows:
            L.append(f"| {name} | " + " | ".join(fn(m) for m in sc["arms"].values()) + " |")
        L.append("")
        for k, v in sc.items():
            if k.startswith("framediff"):
                L.append(f"- **{k}**: {v['differing_frames']} differing frames, f{v['first']}–f{v['last']} (ends {v['last_s']} s; hook window {v['hook_window_s']} s).")
        L += ["", "| caption | verbatim in script | on–off | words | w/s | bbox (x0,y0,x1,y1) | inside safe |", "|---|---|---|---|---|---|---|"]
        for t, c in sc["captions_vs_script"].items():
            lay = sc.get("caption_layout", {}).get(t, {})
            L.append(f"| {t} | {c['verbatim_in_script']} | {c['on_s']:.3f}–{c['off_s']:.3f} | {c['words']} | {c['w_per_s']} | {lay.get('bbox')} | {lay.get('inside_safe')} |")
        L.append("")
    L += r.get("manual_checks_md", [])
    out = r["_path"].parent / "rough-recipe.md"
    out.write_text("\n".join(L) + "\n")
    print("wrote", out)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "-h"
    if cmd == "shared":
        build_shared()
    elif cmd == "build":
        arms = None; frames = None
        if "--arms" in sys.argv:
            arms = sys.argv[sys.argv.index("--arms") + 1].split(",")
        build(sys.argv[2], arms)
    elif cmd == "preview":
        d = Path(os.environ.get("ROUGH_PREVIEW_DIR", "/tmp/rough-preview")); d.mkdir(parents=True, exist_ok=True)
        build(sys.argv[2], [sys.argv[3]], [int(x) for x in sys.argv[4:]], preview_dir=d)
        print("preview frames in", d)
    elif cmd == "check":
        check(sys.argv[2])
    elif cmd == "contact":
        contact(sys.argv[2])
    elif cmd == "report":
        report(sys.argv[2])
    else:
        print(__doc__)
