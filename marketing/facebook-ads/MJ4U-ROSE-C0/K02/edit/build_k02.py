#!/usr/bin/env python3
"""MJ4U-ROSE-C0 K02 cuts (role 06, ROUND CONTROL): 9:16 and per-shot re-framed 4:5, arms A (H02) and B (H03).

Built exactly as K04 (K04/edit/build_k04.py, itself from K21): the MJ4U-133 edit kit (rough.py) does timeline, edit
moves, house captions, encode and the measured self-check; MJ4U-003's caption_zones.py places every card in TOP / LOWER
by face detection + the dome's caption_protect rects; music_bed.py makes the shared ROSE bed; reframe_45.py makes the 4:5.
K02 adds one thing: EDIT-BUILT handwriting on the blank generated notes (HA "purple" being written; 2a the list
"purple / red curls" with "round glasses" being added; 5a the open list Clara reads). Text is drawn in note space,
warped onto the note by a per-frame homography (LK feature track of the counter plane for HA/2a, a per-frame quad fit
of the paper for 5a), and multiplied by a paper-colour mask so hands and pen stay in front of the ink.

VERSION v01-PREVIEW-PENDING. Shot 4b (names close-up) and the end-card plate are PLACEHOLDERS: the owner's real
"Ben & Clara" personalizer preview has not arrived. They are neutral dark cards with a label, never a generated dome
standing in for the real artwork. The file names carry "PREVIEW-PENDING" so they cannot be uploaded by mistake.
When the preview arrives: replace placeholder_4() and the end-card plate with the real-photo plate method of K21
(build_k21.plate), re-run caption zones, and publish as v02 (no placeholder).

Run from the repo root with the rea-video venv (Pillow, numpy, OpenCV):
  PY=~/.local/share/rea-video/.venv/bin/python3
  $PY marketing/facebook-ads/MJ4U-ROSE-C0/K02/edit/build_k02.py prep|zones|build|check|contact|r45|check45
  $PY ... preview A <frame> [<frame> ...]
Deterministic: no random input. Tool: Python 3 + Pillow + numpy + OpenCV + ffmpeg (free text for the recipe).
"""
import copy, hashlib, importlib.util, json, os, re, subprocess, sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
M003 = ROOT / "marketing/facebook-ads/MJ4U-003-C0"
spec = importlib.util.spec_from_file_location("rough", ROOT / "marketing/facebook-ads/MJ4U-133-C0/edit-kit/rough.py")
K = importlib.util.module_from_spec(spec)
spec.loader.exec_module(K)

RECIPE = HERE / "k02-recipe.json"
MEDIA = ROOT / "products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K02"
CUTS = MEDIA / "cuts"
PREP = CUTS / "_prep"
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"

S = copy.deepcopy(K.SHARED)
S["caption"]["size"] = 76            # round standard: 76 px house style
S["caption"].pop("box", None)        # outline + soft shadow, no box (round house style)
S["out_dir"] = str(CUTS)
K.SHARED = S
K.OUT_DIR = CUTS
K.KIT_DIR = PREP

K.out_name = lambda r, arm: CUTS / f"{arm['ad_key']}_916_{r['version']}.mp4"

# ---------------------------------------------------------------- placeholders (no real artwork yet)
BG = (34, 33, 36)
INK = (214, 210, 200)
DIM = (150, 146, 140)


def _dashed_rect(d, box, col, w, dash, gap):
    x0, y0, x1, y1 = box
    for x in range(int(x0), int(x1), dash + gap):
        d.line((x, y0, min(x + dash, x1), y0), fill=col, width=w)
        d.line((x, y1, min(x + dash, x1), y1), fill=col, width=w)
    for y in range(int(y0), int(y1), dash + gap):
        d.line((x0, y, x0, min(y + dash, y1)), fill=col, width=w)
        d.line((x1, y, x1, min(y + dash, y1)), fill=col, width=w)


def _bg(w, h):
    """neutral dark plate with a soft radial lift (gives the push visible texture, nothing product-like)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xx - w / 2) / w) ** 2 + ((yy - h * 0.55) / h) ** 2)
    lift = np.clip(1.0 - r * 1.6, 0, 1)[..., None] * 18
    a = np.array(BG, np.float32)[None, None, :] + lift
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def _lines(d, cx, y, rows, ss):
    for txt, size, col in rows:
        f = ImageFont.truetype(FONT, size * ss)
        d.text((cx, y), txt, font=f, fill=col, anchor="mm")
        y += int(size * 1.45 * ss)


def placeholder_4(out, w=1080, h=1920, ss=2):
    """shot 4 PLACEHOLDER (names close-up). Dashed frame where the real preview will sit (below the TOP card band)."""
    im = _bg(w * ss, h * ss)
    d = ImageDraw.Draw(im)
    box = (90 * ss, 600 * ss, (w - 90) * ss, 1540 * ss)
    _dashed_rect(d, box, DIM, 4 * ss, 26 * ss, 16 * ss)
    _lines(d, w * ss / 2, 820 * ss, [("PLACEHOLDER", 84, INK), ("NAMES CLOSE-UP:", 64, INK), ("real preview pending", 64, INK),
                                     ("", 36, DIM), ("\"Ben & Clara\" export", 52, DIM), ("not for upload", 52, DIM)], ss)
    im.save(out)


def placeholder_plate(out, w=1080, h=1920, ss=2):
    """end-card plate PLACEHOLDER: blank plate only; the end card adds text, lockup, dashed product frame and push."""
    _bg(w * ss, h * ss).save(out)


# ---------------------------------------------------------------- end card (same layout and timing as K21)
EC = {"text": "Personalize yours", "text_size": 76, "text_center_y": 322,
      "logo": "library/brand/logo/lockup-horizontal.png", "logo_w": 560, "logo_center_y": 438,
      "logo_pill": {"pad_x": 28, "pad_y": 16, "rgba": [46, 40, 34, 150], "radius": 22},
      "fg_w": 889, "fg_h": 980, "panel_c_out": [540, 1093], "zoom": [1.0, 1.06], "dur_s": 3.0}
EC45 = {"text_center_y": 150, "logo_center_y": 262, "fg_w": 734, "fg_h": 820, "panel_c_out": [540, 770]}
EC_SS = 2

R = type("R", (), {})()          # namespace reframe_45.endcard45 expects (R.EC, R.endcard_file)
R.EC = EC


def endcard_file():
    key = hashlib.sha256((K.sha256(ROOT / EC["logo"]) + json.dumps(R.EC, sort_keys=True) + "k02-placeholder-v1").encode()).hexdigest()[:10]
    return PREP / f"endcard_ROSE-K02-PLACEHOLDER_{key}_1080x1920_24fps.mkv"


R.endcard_file = endcard_file


def endcard_plate(W, H, e, ss):
    im = _bg(W * ss, H * ss)
    d = ImageDraw.Draw(im)
    cx, cy = e["panel_c_out"]
    box = ((cx - e["fg_w"] / 2) * ss, (cy - e["fg_h"] / 2) * ss, (cx + e["fg_w"] / 2) * ss, (cy + e["fg_h"] / 2) * ss)
    _dashed_rect(d, box, DIM, 4 * ss, 26 * ss, 16 * ss)
    _lines(d, cx * ss, (cy - 80) * ss, [("PLACEHOLDER", 72, INK), ("END-CARD PLATE:", 58, INK), ("real preview pending", 58, INK),
                                        ("not for upload", 48, DIM)], ss)
    return im


def build_endcard(_render_rel=None):
    """end card 32.00-35.00: "Personalize yours" + store lockup fixed in the band above the plate (round standard), over
    a PLACEHOLDER plate, linear push 1.00 -> 1.06 about the plate centre, rendered at 2x (no stepping, K21 v02)."""
    out = R.endcard_file()
    if out.exists():
        return out
    PREP.mkdir(parents=True, exist_ok=True)
    W, H, FPS = K.W, K.H, K.FPS
    e = R.EC
    txt, _ = K.text_block([e["text"]], e["text_size"], e["text_center_y"])
    logo = Image.open(ROOT / e["logo"]).convert("RGBA")
    lh = round(logo.height * e["logo_w"] / logo.width)
    logo = logo.resize((e["logo_w"], lh), Image.LANCZOS)
    pill = e["logo_pill"]
    lock = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lx, ly = (W - e["logo_w"]) // 2, round(e["logo_center_y"] - lh / 2)
    ImageDraw.Draw(lock).rounded_rectangle((lx - pill["pad_x"], ly - pill["pad_y"], lx + e["logo_w"] + pill["pad_x"], ly + lh + pill["pad_y"]),
                                           pill["radius"], fill=tuple(pill["rgba"]))
    lock.alpha_composite(logo, (lx, ly))
    plate = endcard_plate(W, H, e, EC_SS)
    ax, ay = e["panel_c_out"][0] * EC_SS, e["panel_c_out"][1] * EC_SS
    n = K.fr(e["dur_s"])
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "ffv1", "-pix_fmt", "rgb24", str(out)], stdin=subprocess.PIPE)
    for i in range(n):
        z = K.lerp(*e["zoom"], i / max(1, n - 1))
        fr = plate.transform(plate.size, Image.AFFINE, (1 / z, 0, ax - ax / z, 0, 1 / z, ay - ay / z), resample=Image.BICUBIC)
        fr = fr.resize((W, H), Image.LANCZOS).convert("RGBA")
        fr.alpha_composite(lock)
        fr.alpha_composite(txt)
        p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    print("end card:", out.name, n, "frames")
    return out


K.build_endcard = build_endcard

# ---------------------------------------------------------------- edit-built handwriting on the generated blank notes
HAND = "/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf"


def _order(q):
    """4 points -> TL, TR, BR, BL (by angle around the centroid, starting top-left)"""
    q = np.asarray(q, np.float32)
    c = q.mean(0)
    a = np.arctan2(q[:, 1] - c[1], q[:, 0] - c[0])
    q = q[np.argsort(a)]                      # -pi..pi: TL first for an upright quad
    i = int(np.argmin(q.sum(1)))
    return np.roll(q, -i, axis=0)


class Note:
    """One blank note made to carry handwriting.
    spec: ref_t (source s), quad [[x,y]*4] TL,TR,BR,BL in source px at ref_t (TL->TR = writing direction),
          track "lk" (roi [[poly]], features on the note's plane, RANSAC homography, chained) | "quad" (per-frame paper
          quad fit from the paper colour, matched to the previous quad, smoothed over +-2 frames),
          paper_sample [x0,y0,x1,y1] at ref_t, tol / soft (Lab distance ramp), hsv [[lo],[hi]] (quad mode),
          tex_w, lines [{text, u, v (baseline-left, 0-1 note space), size (texture px), reveal [t0,t1] source s}],
          ink [r,g,b,a], blur (frame px)."""

    def __init__(self, spec, seg):
        self.sp, self.seg = spec, seg
        path = K.rp(seg.spec["src"])
        sfps, w, h = K.probe_fps(path)
        self.sfps = sfps
        ref_idx = int(round(spec["ref_t"] * sfps))
        ref = np.asarray(K.decode_frames(path, [ref_idx])[ref_idx])
        q = np.float32(spec["quad"])
        u0, v0, u1, v1 = spec.get("uv_rect", [0, 0, 1, 1])      # texture covers this part of note space (may extend past the quad)
        tw = spec.get("tex_w", 1000)
        th = int(round(tw * (v1 - v0) / (u1 - u0) * np.linalg.norm(q[3] - q[0]) / np.linalg.norm(q[1] - q[0])))
        self.tw, self.th, self.uv = tw, th, (u0, v0, u1, v1)
        Q = cv2.getPerspectiveTransform(np.float32([[0, 0], [1, 0], [1, 1], [0, 1]]), q)            # note space -> ref px
        T = np.array([[(u1 - u0) / tw, 0, u0], [0, (v1 - v0) / th, v0], [0, 0, 1]])                  # texture px -> note space
        self.M = Q @ T
        x0, y0, x1, y1 = spec["paper_sample"]
        lab = cv2.cvtColor(ref, cv2.COLOR_RGB2LAB).astype(np.float32)
        self.paper = np.median(lab[y0:y1, x0:x1].reshape(-1, 3), axis=0)
        # per-line RGBA layers in texture space
        self.layers = []
        for ln in spec["lines"]:
            lay = Image.new("L", (tw, th), 0)
            f = ImageFont.truetype(HAND, ln["size"])
            d = ImageDraw.Draw(lay)
            d.text(((ln["u"] - u0) / (u1 - u0) * tw, (ln["v"] - v0) / (v1 - v0) * th), ln["text"], font=f, fill=255, anchor="ls")
            bb = lay.getbbox()
            self.layers.append((np.asarray(lay, np.float32) / 255.0, bb, ln.get("reveal"), ln.get("reveal_max", 1.0)))
        # homographies ref -> each output frame of the segment
        frames = [np.asarray(f) for f in seg.frames]
        src_idx = seg.idx
        self.H = self._track(ref, ref_idx, frames, src_idx)

    def _track(self, ref, ref_idx, frames, src_idx):
        sp = self.sp
        n = len(frames)
        pos = int(np.searchsorted(np.array(src_idx), ref_idx))
        seq = [ref] + frames                     # 0 = ref, k+1 = output frame k
        order_f = [0] + [k + 1 for k in range(pos, n)]
        order_b = [0] + [k + 1 for k in range(pos - 1, -1, -1)]
        H = {0: np.eye(3)}
        if sp["track"] == "lk":
            gray = {}
            g = lambda k: gray.setdefault(k, cv2.cvtColor(seq[k], cv2.COLOR_RGB2GRAY))
            base = np.zeros(ref.shape[:2], np.uint8)
            for p in sp["roi"]:
                cv2.fillPoly(base, [np.int32(p)], 255)
            for order in (order_f, order_b):
                for a, b in zip(order, order[1:]):
                    m = cv2.warpPerspective(base, H[a], base.shape[::-1])
                    pts = cv2.goodFeaturesToTrack(g(a), 400, 0.01, 8, mask=m)
                    p1, st, _ = cv2.calcOpticalFlowPyrLK(g(a), g(b), pts, None, winSize=(31, 31), maxLevel=3)
                    ok = st.ravel() == 1
                    Hab, _ = cv2.findHomography(pts[ok], p1[ok], cv2.RANSAC, 2.0)
                    H[b] = Hab @ H[a]
        else:   # per-frame quad fit of the paper
            q_ref = np.float32(sp["quad"])
            lo, hi = sp["hsv"]
            quads = {0: q_ref}
            for order in (order_f, order_b):
                for a, b in zip(order, order[1:]):
                    hsv = cv2.cvtColor(seq[b], cv2.COLOR_RGB2HSV)
                    m = cv2.inRange(hsv, tuple(lo), tuple(hi))
                    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
                    nl, lab, st, cen = cv2.connectedComponentsWithStats(m)
                    prev = quads[a]
                    best = min(range(1, nl), key=lambda i: np.linalg.norm(cen[i] - prev.mean(0)) - 0.001 * st[i, 4])
                    cnt, _ = cv2.findContours((lab == best).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                    hull = cv2.convexHull(max(cnt, key=cv2.contourArea))
                    eps, ap = 0.01, None
                    while eps < 0.2:
                        ap = cv2.approxPolyDP(hull, eps * cv2.arcLength(hull, True), True).reshape(-1, 2)
                        if len(ap) <= 4:
                            break
                        eps += 0.005
                    if len(ap) != 4:
                        quads[b] = prev
                        continue
                    ap = np.float32(ap)
                    # match corners to the previous quad (nearest), keep corner identity
                    cand = [np.roll(ap, k, axis=0) for k in range(4)] + [np.roll(ap[::-1], k, axis=0) for k in range(4)]
                    quads[b] = min(cand, key=lambda c: float(np.abs(c - prev).sum()))
            keys = sorted(quads)
            # smooth each frame's quad over +-2 neighbouring output frames (index order)
            outq = {k: quads[k + 1] for k in range(n)}
            for k in range(n):
                nb = [outq[j] for j in range(max(0, k - 2), min(n, k + 3))]
                H[k + 1] = cv2.getPerspectiveTransform(q_ref, np.mean(nb, axis=0).astype(np.float32))
        return [H[k + 1] for k in range(n)]

    def draw(self, im, i):
        """composite the handwriting onto source frame im (PIL RGB) = output frame i of the segment"""
        sp = self.sp
        t = self.seg.idx[i] / self.sfps
        tex = np.zeros((self.th, self.tw), np.float32)
        for a, bb, rv, rmax in self.layers:
            if bb is None:
                continue
            if rv:
                u = min(max((t - rv[0]) / (rv[1] - rv[0]), 0.0), 1.0) * rmax
                if u <= 0:
                    continue
                xcut = int(round(bb[0] + u * (bb[2] - bb[0])))
                a = a.copy(); a[:, xcut:] = 0
            tex = np.maximum(tex, a)
        if tex.max() <= 0:
            return im
        A = self.H[i] @ self.M
        arr = np.asarray(im).astype(np.float32)
        h, w = arr.shape[:2]
        alpha = cv2.warpPerspective(tex, A, (w, h), flags=cv2.INTER_LINEAR)
        if sp.get("blur", 0) > 0:
            alpha = cv2.GaussianBlur(alpha, (0, 0), sp["blur"])
        lab = cv2.cvtColor(arr.astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)
        wgt = np.array(sp.get("lab_w", [1.0, 1.0, 1.0]), np.float32)          # weight L / a / b (a = red: keeps skin off the paper)
        dE = np.linalg.norm((lab - self.paper[None, None, :]) * wgt[None, None, :], axis=2)
        paper = np.clip(1.0 - (dE - sp.get("tol", 18)) / sp.get("soft", 10), 0, 1)
        paper = cv2.GaussianBlur(paper, (0, 0), 1.0)
        ink = sp.get("ink", [34, 36, 62, 0.9])
        a = (alpha * paper * ink[3])[..., None]
        arr = arr * (1 - a) + np.array(ink[:3], np.float32)[None, None, :] * a
        return Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8))


_load = K.Segment.load
_base = K.Segment.base


def _seg_load(self):
    _load(self)
    if self.spec.get("notes") and self.type == "clip":
        self.notes = [Note(n, self) for n in self.spec["notes"]]


def _seg_base(self, i):
    im = _base(self, i)
    for nt in getattr(self, "notes", []) or []:
        im = nt.draw(im, i)
    return im


def _seg_unload(self):
    self.frames = None
    self.notes = None


K.Segment.load = _seg_load
K.Segment.base = _seg_base
K.Segment.unload = _seg_unload

# ---------------------------------------------------------------- captions: zones by detection, dome protected
_cz = importlib.util.spec_from_file_location("caption_zones", M003 / "caption_zones.py")
CZ = importlib.util.module_from_spec(_cz); _cz.loader.exec_module(CZ)
CZ.panels = lambda rgb, concept, min_inliers=14: []      # MJ4U-003 suncatcher matcher: not this product
CZ.install(K)

_mb = importlib.util.spec_from_file_location("music_bed", M003 / "music_bed.py")
MB = importlib.util.module_from_spec(_mb); _mb.loader.exec_module(MB); MB.install(K, RECIPE, PREP)


def prep():
    PREP.mkdir(parents=True, exist_ok=True)
    placeholder_4(PREP / "K02-4b-PLACEHOLDER-2x.png")
    placeholder_plate(PREP / "K02-6-PLACEHOLDER-plate-2x.png")
    print("placeholders in", PREP)


# ---------------------------------------------------------------- checks beyond the kit (as K21)
def dup_frames(path, segs):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:v", "-f", "framemd5", "-"], capture_output=True, text=True).stdout
    md = [ln.split(",")[-1].strip() for ln in out.splitlines() if ln and not ln.startswith("#")]
    return {sid: sum(1 for i in range(f0 + 1, f1) if md[i] == md[i - 1]) for sid, f0, f1 in segs}


def min_step(path, segs):
    """smallest mean-abs-luma step between consecutive frames inside each still segment (270 px wide): stills must move."""
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", "scale=270:-2,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    hh = 480 if "_916_" in str(path) else 338
    a = np.frombuffer(out, np.uint8)
    n = len(a) // (270 * hh)
    a = a[:n * 270 * hh].reshape(n, hh, 270).astype(np.int16)
    return {sid: round(float(min(np.abs(a[i] - a[i - 1]).mean() for i in range(f0 + 1, f1))), 3) for sid, f0, f1 in segs}


def cut_scores(path, planned):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vf", "scdet=threshold=0,metadata=print:key=lavfi.scd.score",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    sc = [float(x) for x in re.findall(r"lavfi.scd.score=([\d.]+)", err)]
    at = {c: round(max(sc[max(0, c - 1):c + 2]), 3) for c in planned}
    near = {i for c in planned for i in range(c - 1, c + 2)}
    other = max(v for i, v in enumerate(sc) if i not in near)
    return {"at_planned_cuts": at, "max_elsewhere": round(other, 3), "min_cut_over_max_elsewhere": round(min(at.values()) / max(other, 1e-6), 2)}


def cap_rows(r, a):
    rows = []
    cards = sorted(a["caps"], key=lambda c: c["f0"])
    for i, c in enumerate(cards):
        words = len(" ".join(c["lines"]).split())
        chars = len(" ".join(c["lines"]))
        on = (c["f1"] - c["f0"]) / K.FPS
        need = max(1.5, 0.5 + 0.33 * words)
        gap = None if i == 0 else round((c["f0"] - cards[i - 1]["f1"]) / K.FPS, 3)
        shots = [e["seg"] for e in a["tl"] if max(c["f0"], e["f0"]) < min(c["f1"], e["f1"])]
        cuts_in = [e["f0"] for e in a["tl"] if c["f0"] < e["f0"] < c["f1"]]
        dist = min([abs(c["f0"] - e["f0"]) for e in a["tl"] if e["f0"] > 0] + [abs(c["f1"] - e["f0"]) for e in a["tl"] if e["f0"] > 0])
        rows.append({"text": " / ".join(c["lines"]), "on_s": round(c["f0"] / K.FPS, 3), "off_s": round(c["f1"] / K.FPS, 3),
                     "dur_s": round(on, 3), "words": words, "w_per_s": round(words / on, 2), "cps": round(chars / on, 1),
                     "min_on_s": round(need, 2), "lines": len(c["lines"]), "max_line_chars": max(len(x) for x in c["lines"]),
                     "gap_before_s": gap, "shots_under": shots, "cuts_while_up": cuts_in, "min_frames_from_a_cut": dist,
                     "zone_center_y": c.get("zone_center_y"),
                     "ok": words / on <= 2.5 + 1e-6 and chars / on <= 17 and on >= need - 0.5 / K.FPS and len(c["lines"]) <= 2
                     and max(len(x) for x in c["lines"]) <= 30 and words <= 8 and (gap is None or gap < 1e-6 or gap >= 0.5 - 1e-6)})
    return rows


def check2():
    K.check(RECIPE)
    r = K.load_recipe(RECIPE)
    sc = json.loads((HERE / "rough-selfcheck.json").read_text())
    sc["readme_2a_captions"] = {k: cap_rows(r, a) for k, a in r["_arms"].items()}
    sc["dup_frames_in_clip_segments"], sc["still_min_step"], sc["cut_scores"], sc["shot_lengths_s"] = {}, {}, {}, {}
    for k, a in r["_arms"].items():
        p = K.out_name(r, a)
        clips = [(e["seg"], e["f0"], e["f1"]) for e in a["tl"] if r["segments"][e["seg"]]["type"] == "clip"]
        stills = [(e["seg"], e["f0"], e["f1"]) for e in a["tl"] if r["segments"][e["seg"]]["type"] in ("still", "endcard")]
        sc["dup_frames_in_clip_segments"][k] = dup_frames(p, clips)
        sc["still_min_step"][k] = min_step(p, stills)
        sc["cut_scores"][k] = cut_scores(p, sorted({e["f0"] for e in a["tl"]} - {0}))
        sc["shot_lengths_s"][k] = {e["seg"]: round((e["f1"] - e["f0"]) / K.FPS, 3) for e in a["tl"]}
    sc["names_on_screen_frames"] = "n/a: shot 4 and end card are PLACEHOLDERS (real preview pending)"
    (HERE / "selfcheck-916.json").write_text(json.dumps(sc, indent=1))
    (HERE / "rough-selfcheck.json").unlink()
    print(json.dumps({k: sc[k] for k in ("dup_frames_in_clip_segments", "still_min_step", "cut_scores", "shot_lengths_s")}, indent=1))


def r45(cmd="build"):
    """4:5 (1080x1350) per-shot re-frame through MJ4U-003's reframe_45.py, with this file as the concept wrapper."""
    sp = importlib.util.spec_from_file_location("reframe_45", M003 / "reframe_45.py")
    RF = importlib.util.module_from_spec(sp); sp.loader.exec_module(RF)
    me = sys.modules[__name__]
    RF.load_wrapper = lambda concept: (me, K, RECIPE, CZ)
    RF.EC45 = EC45
    RF.out_name = lambda K_, r, arm: CUTS / f"{arm['ad_key']}_45_{r['version']}.mp4"
    if cmd == "plan":
        RF.print_plan(RF.plan(K, CZ, RF.apply_moves(K.load_recipe(RECIPE))))
    else:
        RF.build("K02")


def check45():
    r = K.load_recipe(RECIPE)
    res = {"arms": {}}
    paths = {k: CUTS / f"{a['ad_key']}_45_{r['version']}.mp4" for k, a in r["_arms"].items()}
    for k, a in r["_arms"].items():
        m = K.measure(paths[k])
        m["duration_ok"] = abs(m["video"]["frames"] - K.NFR) <= 1
        planned = sorted({e["f0"] for e in a["tl"]} - {0})
        m["planned_cuts"] = planned
        m["cuts_missing"] = [c for c in planned if not any(abs(c - d) <= 1 for d in m["scene_cuts_frames"])]
        m["cuts_extra"] = [d for d in m["scene_cuts_frames"] if not any(abs(c - d) <= 1 for c in planned)]
        clips = [(e["seg"], e["f0"], e["f1"]) for e in a["tl"] if r["segments"][e["seg"]]["type"] == "clip"]
        stills = [(e["seg"], e["f0"], e["f1"]) for e in a["tl"] if r["segments"][e["seg"]]["type"] in ("still", "endcard")]
        m["dup_frames_in_clip_segments"] = dup_frames(paths[k], clips)
        m["still_min_step"] = min_step(paths[k], stills)
        m["cut_scores"] = cut_scores(paths[k], planned)
        res["arms"][k] = m
    md = {k: K.frame_md5s(p) for k, p in paths.items()}
    diff = [i for i, (x, y) in enumerate(zip(md["A"], md["B"])) if x != y]
    res["framediff_A_vs_B"] = {"differing_frames": len(diff), "first": diff[0] if diff else None, "last": diff[-1] if diff else None,
                               "last_s": (diff[-1] + 1) / K.FPS if diff else None, "hook_window_s": r.get("hook_window_s")}
    (HERE / "selfcheck-45.json").write_text(json.dumps(res, indent=1))
    for k, m in res["arms"].items():
        print(k, m["video"]["w"], m["video"]["h"], m["video"]["frames"], m["loudness"], m["cuts_missing"], m["cuts_extra"], m["black"], m["freeze"],
              m["dup_frames_in_clip_segments"], m["still_min_step"], m["cut_scores"]["min_cut_over_max_elsewhere"])
    print(res["framediff_A_vs_B"])


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "-h"
    if cmd == "prep":
        prep()
    elif cmd == "build":
        K.build(RECIPE)
    elif cmd == "zones":
        CZ.assign(K, RECIPE, os.environ.get("CZ_DEBUG_DIR"))
    elif cmd == "preview":
        d = Path(os.environ.get("ROUGH_PREVIEW_DIR", "/tmp/rough-preview")); d.mkdir(parents=True, exist_ok=True)
        K.build(RECIPE, [sys.argv[2]], [int(x) for x in sys.argv[3:]], preview_dir=d)
        print("preview frames in", d)
    elif cmd == "check":
        check2()
    elif cmd == "contact":
        K.contact(RECIPE)
    elif cmd == "check45":
        check45()
    elif cmd == "r45":
        r45(sys.argv[2] if len(sys.argv) > 2 else "build")
    else:
        print(__doc__)
