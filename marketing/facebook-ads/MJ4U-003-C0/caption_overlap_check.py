#!/usr/bin/env python3
"""Independent caption-overlap check on the FINAL encoded MJ4U-003 C0 cuts (owner 2026-12-03: captions must not
cover faces, the suncatcher or a name, and sit only in the TOP or LOWER zone).

For every caption card of every arm it samples the encoded mp4 every 6 frames (0.25 s) plus the card's first and last
frame, re-renders the same frames WITHOUT captions through the edit kit, and takes the caption's real position from the
pixel difference (encoded vs caption-free), so a wrong zone in the build would show up here. On the caption-free
frame it detects faces (YuNet, looser threshold 0.5 than the placer's 0.6, with landmarks), dogs (YOLOX) and the
suncatcher (SIFT match of the real design / the art canvas rect) and reports per card:
  eye_mouth  caption box touches a landmark (eyes, nose, mouth corners) or the inner 60 % of a face box  -> must be 0
  face_box   caption box touches a face box grown by 25 % of its height (35 % above)                      -> reported
  protect    caption box touches the suncatcher / artwork / a dog box                                    -> reported
  zone       measured caption centre is in TOP (y 250-470) or LOWER (y 1300-1520)                         -> must hold

  PY=~/.local/share/rea-video/.venv/bin/python3
  $PY marketing/facebook-ads/MJ4U-003-C0/caption_overlap_check.py [K01 K03 ...]
Writes marketing/facebook-ads/MJ4U-003-C0/caption-overlap-check.json.
"""
import importlib.util, json, os, subprocess, sys
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CUTS = {"K01": ["B"], "K03": ["A", "B"], "K06": ["A", "B"], "K09": ["B"], "K11": ["A", "B"], "K21": ["A", "B"]}
REVIEW = []
BANDS = {"TOP": (250, 470), "LOWER": (1300, 1520)}


def load_wrapper(k):
    p = next((HERE / k / "plenx-build").glob("rough_*_plenx.py"))
    os.environ["PLENX_RECIPE"] = "plenx-recipe-35s.json"
    os.environ["K11_RECIPE"] = "plenx-recipe-35s.json"
    sp = importlib.util.spec_from_file_location(f"w_{k}", p)
    w = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(w)
    return w


def decode(path, frames, W, H):
    """stream-decode the whole file and keep the wanted frame indices."""
    want, got = set(frames), {}
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n, sz = 0, W * H * 3
    while True:
        buf = p.stdout.read(sz)
        if len(buf) < sz:
            break
        if n in want:
            got[n] = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        n += 1
    p.wait()
    assert set(got) == want, (path, sorted(want - set(got))[:5])
    return got


def caption_bbox(enc, clean):
    """bbox of the burned caption: pixels that are near-white in the encoded frame but not in the caption-free
    render (the white Arial glyphs), taken from the densest band of rows (the caption lines), then grown by the
    10 px outline + shadow."""
    ge = cv2.cvtColor(enc, cv2.COLOR_RGB2GRAY).astype(np.int16)
    gc = cv2.cvtColor(clean, cv2.COLOR_RGB2GRAY).astype(np.int16)
    m = (((ge > 215) & (ge - gc > 60)) | ((ge < 45) & (gc - ge > 90))).astype(np.uint8)   # white glyphs or black outline
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    rows = m.sum(1)
    on = rows > 25
    if not on.any():
        return None
    # group text rows (allow 60 px gaps between the two lines), keep the group with the most glyph pixels
    runs, cur = [], None
    for y in np.where(on)[0]:
        if cur and y - cur[1] <= 60:
            cur[1] = y
        else:
            cur = [y, y]; runs.append(cur)
    y0, y1 = max(runs, key=lambda r: rows[r[0]:r[1] + 1].sum())
    xs = np.where(m[y0:y1 + 1].sum(0) > 0)[0]
    return (int(xs.min()) - 12, int(y0) - 12, int(xs.max()) + 12, int(y1) + 12)


def main(sel):
    out = {"rule": __doc__.split("\n\n")[1], "cuts": {}, "totals": {}}
    tot = dict(cards=0, samples=0, eye_mouth=0, face_box=0, protect=0, zone_bad=0, no_caption_found=0)
    for k in sel:
        w = load_wrapper(k)
        K, CZ = w.K, w.CZ
        r = K.load_recipe(w.RECIPE)
        for aid in CUTS[k]:
            a = r["_arms"][aid]
            path = K.out_name(r, a)
            cards = sorted(a["caps"], key=lambda c: c["f0"])
            frames = sorted({n for c in cards for n in CZ.sample_frames(c)})
            enc = decode(path, frames, K.W, K.H)
            needs = {}
            for n in frames:
                e = next(e for e in a["tl"] if e["f0"] <= n < e["f1"])
                needs[n] = (e["seg"], n - e["f0"])
            clean = CZ.render_samples(K, r, set(needs.values()))
            rows = []
            for c in cards:
                row = dict(text=" / ".join(c["lines"]), start_s=c["start_s"], end_s=c["end_s"], placed_zone_y=c.get("zone_center_y"),
                           samples=0, eye_mouth=[], face_box=[], protect=[], zone_bad=[], no_caption_found=[])
                for n in CZ.sample_frames(c):
                    rgb, prot = clean[needs[n]]
                    t = round(n / K.FPS, 2)
                    bb = caption_bbox(enc[n], rgb)
                    row["samples"] += 1
                    if bb is None:
                        row["no_caption_found"].append(t); continue
                    cy = (bb[1] + bb[3]) / 2
                    if not any(lo <= cy <= hi and lo - 40 <= bb[1] and bb[3] <= hi + 40 for lo, hi in BANDS.values()):
                        row["zone_bad"].append([t, bb])
                    for f in CZ.faces(rgb, thr=0.5):
                        if CZ.touches_eyes_mouth(f, bb):
                            row["eye_mouth"].append(t)
                            REVIEW.append((f"{k}-{aid} {t:.2f}s s{f['score']:.2f}", enc[n], f["raw"], bb))
                        if CZ.inter(f["box"], bb) > 0:
                            row["face_box"].append(t)
                    sp = r["segments"][needs[n][0]]
                    pr = list(prot) + [x[:4] for x in CZ.animals(rgb)]
                    if sp["type"] in ("clip", "still") and not CZ.is_art_canvas(sp):
                        pr += CZ.panels(rgb, r["concept"])
                    if any(CZ.inter(p, bb) > 0 for p in pr):
                        row["protect"].append(t)
                for key in ("eye_mouth", "face_box", "protect", "zone_bad", "no_caption_found"):
                    row[key] = sorted(set(row[key])) if key != "zone_bad" else row[key]
                    tot[key] += 1 if row[key] else 0
                tot["cards"] += 1
                tot["samples"] += row["samples"]
                rows.append(row)
                flag = [kk for kk in ("eye_mouth", "face_box", "protect", "zone_bad", "no_caption_found") if row[kk]]
                print(f"{k}-{aid} {c['start_s']:5.2f}-{c['end_s']:5.2f} y{row['placed_zone_y']} n={row['samples']:2d} "
                      + ("OK" if not flag else " ".join(f"{kk}@{row[kk][:4]}" for kk in flag)) + f"  | {row['text']}")
            out["cuts"][f"{k}-{aid}"] = dict(file=str(path.relative_to(ROOT)), cards=rows)
    out["totals"] = tot
    print("TOTALS (cards with >=1 hit):", tot)
    (HERE / "caption-overlap-check.json").write_text(json.dumps(out, indent=1))
    rd = os.environ.get("REVIEW_DIR")
    if rd and REVIEW:      # eye/mouth hits as tiles for a human look (face box red, caption box green)
        from PIL import Image, ImageDraw
        tiles = []
        for lab, im, fb, bb in REVIEW[:40]:
            t_ = Image.fromarray(im).copy(); d_ = ImageDraw.Draw(t_)
            d_.rectangle(fb, outline=(255, 0, 0), width=8); d_.rectangle(bb, outline=(0, 255, 0), width=6)
            t_ = t_.resize((180, 320)); ImageDraw.Draw(t_).text((4, 4), lab, fill=(255, 255, 0))
            tiles.append(t_)
        sh = Image.new("RGB", (180 * 10, 320 * ((len(tiles) + 9) // 10)))
        for i_, t_ in enumerate(tiles):
            sh.paste(t_, ((i_ % 10) * 180, (i_ // 10) * 320))
        Path(rd).mkdir(parents=True, exist_ok=True); sh.save(Path(rd) / "eye-mouth-review.jpg", quality=80)
    return tot


if __name__ == "__main__":
    t = main(sys.argv[1:] or list(CUTS))
    sys.exit(1 if t["eye_mouth"] or t["zone_bad"] or t["no_caption_found"] else 0)
