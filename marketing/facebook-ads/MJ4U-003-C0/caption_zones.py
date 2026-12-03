#!/usr/bin/env python3
"""Per-card caption placement for the MJ4U-003 C0 cuts (owner 2026-12-03: "the caption kind of middle of the scene
and cover up the characters").

Rule: every caption card sits in one of two zones on 1080x1920, never the middle:
  TOP    centre y 360  (box ~ y 270-450)
  LOWER  centre y 1410 (box ~ y 1320-1500; owner-approved exception to the Meta bottom-35 % rule of thumb)
For each card the composed frames it covers are rendered WITHOUT captions (every 6 frames = 0.25 s, plus first and
last), faces are found with OpenCV YuNet (box grown by 25 % of face height, 35 % above for hair) and the suncatcher /
artwork, the suncatcher on generated shots (SIFT match of the real design, designs/<concept>.png) and every\ndog/cat (OpenCV YOLOX-s, COCO) are protected (segment "caption_protect": [[x0,y0,x1,y1],...] in source pixels, moved with the segment's
move; real-artwork close-ups (shot-4 / names canvases, full-frame artwork clips) protect the dog
silhouette(s) + name line found in the design export automatically). The zone whose caption box
touches nothing across all samples wins; if both are clear, the one over emptier picture (lower edge density) wins,
with a small bonus for keeping the previous card's zone. If neither is clear, the zone with least overlap that keeps
off every eye/mouth (YuNet landmarks + inner 60 % of the face box) is used and flagged.

Use from a wrapper, after the wrapper has set its paths:
    CZ = <import this file>; CZ.install(K)
install() wraps K.load_recipe (cards get "zone_center_y" from <recipe dir>/<recipe stem>.caption-zones.json) and K.build (a full
build first recomputes the zones, then builds, then adds the zone report to rough-captions-layout.json).
"""
import json, os
from pathlib import Path

import cv2
import numpy as np

ZONES = {"TOP": 360, "LOWER": 1410}
STEP = 6
FACE_MODEL = Path.home() / ".local/share/rea-video/models/face_detection_yunet_2023mar.onnx"
OBJ_MODEL = Path.home() / ".local/share/rea-video/models/object_detection_yolox_2022nov.onnx"   # opencv_zoo YOLOX-s (COCO)
ANIMALS = {15: "cat", 16: "dog"}
_det = {}


DESIGNS = Path(__file__).resolve().parents[3] / "products/suncatcher-dog-memorial/ads/MJ4U-003-C0/designs"


def art_core(concept):
    """the dog silhouette(s) + name line in design px: thick black blobs inside the panel (lead lines removed by a
    45 px opening), union bbox grown 60 px, extended down to the bottom bar (y 1600) where the name/paws sit."""
    k = ("core", concept)
    if k not in _det:
        g = cv2.imread(str(DESIGNS / f"{concept}.png"), cv2.IMREAD_GRAYSCALE)
        m = (g < 50).astype(np.uint8)
        z = np.zeros_like(m); z[260:1600, 260:1790] = m[260:1600, 260:1790]
        z = cv2.morphologyEx(z, cv2.MORPH_OPEN, np.ones((45, 45), np.uint8))
        n, _, st, _ = cv2.connectedComponentsWithStats(z)
        big = [st[i] for i in range(1, n) if st[i, 4] > 20000]
        x0 = min(b[0] for b in big); y0 = min(b[1] for b in big)
        x1 = max(b[0] + b[2] for b in big); y1 = max(b[1] + b[3] for b in big)
        _det[k] = [float(x0 - 60), float(y0 - 60), float(x1 + 60), float(max(y1 + 60, 1600))]
    return _det[k]


PANEL = [0, 0, 2048, 1720]     # the panel (frame included) inside the 2048 design export; rows below = sill/margin


def _sift_art(concept):
    k = ("art", concept)
    if k not in _det:
        art = cv2.imread(str(DESIGNS / f"{concept}.png"), cv2.IMREAD_GRAYSCALE)
        art = cv2.resize(art, (800, 800), interpolation=cv2.INTER_AREA)
        sift = cv2.SIFT_create(4000)
        kp, des = sift.detectAndCompute(art, None)
        _det[k] = (sift, art.shape, kp, des)
    return _det[k]


def panels(rgb, concept, min_inliers=14):
    """the suncatcher on generated shots: SIFT match of the concept's real artwork (designs/<concept>.png) to the
    frame, RANSAC homography; returns [(x0,y0,x1,y1)] of the projected panel (grown 6 %)."""
    sift, (ah, aw), kp, des = _sift_art(concept)
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    kf, df = sift.detectAndCompute(g, None)
    if df is None or len(kf) < 10:
        return []
    m = cv2.BFMatcher(cv2.NORM_L2).knnMatch(des, df, k=2)
    good = [a for a, b in (x for x in m if len(x) == 2) if a.distance < 0.75 * b.distance]
    if len(good) < min_inliers:
        return []
    src = np.float32([kp[a.queryIdx].pt for a in good]).reshape(-1, 1, 2)
    dst = np.float32([kf[a.trainIdx].pt for a in good]).reshape(-1, 1, 2)
    Hm, inl = cv2.findHomography(src, dst, cv2.RANSAC, 6.0)
    if Hm is None or int(inl.sum()) < min_inliers:
        return []
    f = aw / 2048.0

    def proj(rc):
        x0, y0, x1, y1 = [v * f for v in rc]
        q = cv2.perspectiveTransform(np.float32([[x0, y0], [x1, y0], [x1, y1], [x0, y1]]).reshape(-1, 1, 2), Hm).reshape(-1, 2)
        return q.min(0), q.max(0)
    (x0, y0), (x1, y1) = proj(PANEL)
    w_, h_ = x1 - x0, y1 - y0
    if w_ < 20 or h_ < 20 or w_ > 4 * rgb.shape[1] or h_ > 4 * rgb.shape[0]:
        return []
    # inlier spread must cover the box (a degenerate homography from a few clustered points is rejected)
    ip = dst[inl.ravel() > 0].reshape(-1, 2)
    if np.ptp(ip[:, 0]) < 0.25 * w_ or np.ptp(ip[:, 1]) < 0.25 * h_:
        return []
    if h_ > 0.6 * rgb.shape[0]:     # artwork close-up filling the frame: protect the dog(s) + name, not the whole glass
        (x0, y0), (x1, y1) = proj(art_core(concept))
        return [(float(x0), float(y0), float(x1), float(y1))]
    return [(float(x0 - 0.04 * w_), float(y0 - 0.04 * h_), float(x1 + 0.04 * w_), float(y1 + 0.04 * h_))]


def animals(rgb, thr=0.35):
    """dogs/cats (YOLOX-s, COCO, opencv_zoo) -> [(x0,y0,x1,y1,label,score)]. A dog is the story subject of every
    MJ4U-003 ad: its whole box is protected like a face."""
    if "yolox" not in _det:
        _det["yolox"] = cv2.dnn.readNet(str(OBJ_MODEL))
    net = _det["yolox"]
    h, w = rgb.shape[:2]
    r = min(640 / h, 640 / w)
    im = cv2.resize(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR), (round(w * r), round(h * r)), interpolation=cv2.INTER_LINEAR)
    pad = np.full((640, 640, 3), 114, np.uint8)
    pad[:im.shape[0], :im.shape[1]] = im
    net.setInput(cv2.dnn.blobFromImage(pad))
    o = net.forward()[0]
    grids, strides = [], []
    for st in (8, 16, 32):
        g = 640 // st
        yv, xv = np.meshgrid(np.arange(g), np.arange(g), indexing="ij")
        grids.append(np.stack((xv, yv), 2).reshape(-1, 2)); strides.append(np.full((g * g, 1), st))
    grids, strides = np.concatenate(grids), np.concatenate(strides)
    xy = (o[:, :2] + grids) * strides
    wh = np.exp(o[:, 2:4]) * strides
    sc = o[:, 4:5] * o[:, 5:]
    out = []
    for cid, lab in ANIMALS.items():
        s_ = sc[:, cid]
        m = s_ > thr
        if not m.any():
            continue
        b = np.concatenate([xy[m] - wh[m] / 2, wh[m]], 1) / r
        keep = cv2.dnn.NMSBoxes(b.tolist(), s_[m].tolist(), thr, 0.45)
        for i in np.array(keep).reshape(-1):
            x, y, bw, bh = b[i]
            out.append((float(x), float(y), float(x + bw), float(y + bh), lab, float(s_[m][i])))
    return out


def detector(w, h, thr=0.6):
    k = (w, h, thr)
    if k not in _det:
        d = cv2.FaceDetectorYN.create(str(FACE_MODEL), "", (w, h), thr, 0.3, 5000)
        _det[k] = d
    return _det[k]


def faces(rgb, thr=0.6):
    """rgb uint8 HxWx3 -> list of dict(box=(x0,y0,x1,y1), core=(...), lm=[(x,y)*5], score). Runs at full size and
    at 2x on the frame (small faces)."""
    h, w = rgb.shape[:2]
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    out = []
    for sc in (1.0, 2.0):
        im = bgr if sc == 1.0 else cv2.resize(bgr, None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC)
        d = detector(im.shape[1], im.shape[0], thr)
        _, res = d.detect(im)
        if res is None:
            continue
        for f in res:
            x, y, fw, fh = (f[:4] / sc).tolist()
            if fw < 10 or fh < 10:
                continue
            lm = [(float(f[4 + 2 * i] / sc), float(f[5 + 2 * i] / sc)) for i in range(5)]
            out.append(dict(raw=(x, y, x + fw, y + fh), lm=lm, score=float(f[14])))
    # merge duplicates across scales
    keep = []
    for f in sorted(out, key=lambda f: -f["score"]):
        if all(iou(f["raw"], g["raw"]) < 0.3 for g in keep):
            keep.append(f)
    for f in keep:
        x0, y0, x1, y1 = f["raw"]
        fh = y1 - y0
        f["box"] = (x0 - 0.25 * fh, y0 - 0.35 * fh, x1 + 0.25 * fh, y1 + 0.25 * fh)
        cx, cy, fw = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0
        f["core"] = (cx - 0.3 * fw, cy - 0.3 * fh, cx + 0.3 * fw, cy + 0.3 * fh)
    return keep


def iou(a, b):
    i = inter(a, b)
    u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u > 0 else 0.0


def inter(a, b):
    return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))


def touches_eyes_mouth(f, bb):
    if inter(f["core"], bb) > 0:
        return True
    return any(bb[0] <= x <= bb[2] and bb[1] <= y <= bb[3] for x, y in f["lm"])


CONCEPT = [None]


def is_art_canvas(sp):
    """real-artwork close-up: the 2048 export untouched at (0,0) on a taller canvas (K06 shot-4 method)."""
    return sp["type"] == "still" and str(sp.get("src", "")).endswith(("-shot4-canvas.png", "-names-canvas.png"))


def protect_rects(seg, li):
    """caption_protect rects (source px) of a segment, mapped to output px for local frame li."""
    sp = seg.spec
    rects = list(sp.get("caption_protect", []))
    fixed = [tuple(x) for x in sp.get("caption_protect_out", [])]   # output px, for segments without a move
    if is_art_canvas(sp):
        rects.append(art_core(CONCEPT[0]))      # dog silhouette(s) + name line of the real export on the canvas
    if not rects:
        return fixed
    s, sx0, sy0 = seg.transform(li)
    return fixed + [((x0 - sx0) * s, (y0 - sy0) * s, (x1 - sx0) * s, (y1 - sy0) * s) for x0, y0, x1, y1 in rects]


def zone_bbox(K, c, zy, pad=6):
    _, bb = K.text_block(c["lines"], c.get("size", K.SHARED["caption"]["size"]), zy)
    return (bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad)


def sample_frames(c):
    return sorted(set(range(c["f0"], c["f1"], STEP)) | {c["f1"] - 1})


def render_samples(K, r, needs):
    """needs: {(sid, li)} -> {(sid, li): (rgb np.uint8, protect rects)} rendered caption-free through the kit."""
    CONCEPT[0] = r["concept"]
    lens = K.seg_lengths(r)
    out = {}
    by_seg = {}
    for sid, li in needs:
        by_seg.setdefault(sid, set()).add(li)
    for sid, lis in by_seg.items():
        spec = r["segments"][sid]
        if spec["type"] == "endcard" and "_endcard_path" not in spec:
            spec["_endcard_path"] = str(K.build_endcard((r.get("endcard") or {}).get("render")))
        seg = K.Segment(sid, spec, lens[sid])
        if seg.type != "slate":
            seg.load()
        for li in sorted(lis):
            out[(sid, li)] = (np.array(seg.render(li).convert("RGB")), protect_rects(seg, li))
        seg.unload()
    return out


def assign(K, recipe_path, debug_dir=None):
    os.environ["CZ_DISABLE"] = "1"
    try:
        r = K.load_recipe(recipe_path)
    finally:
        os.environ.pop("CZ_DISABLE", None)
    CONCEPT[0] = r["concept"]
    needs = set()
    for a in r["_arms"].values():
        for c in a["caps"]:
            for n in sample_frames(c):
                e = next(e for e in a["tl"] if e["f0"] <= n < e["f1"])
                needs.add((e["seg"], n - e["f0"]))
    frames = render_samples(K, r, needs)
    fcache = {k: faces(v[0]) for k, v in frames.items()}
    for k, v in frames.items():     # dogs/cats join the protected rects of that frame
        v[1].extend(a[:4] for a in animals(v[0]))
        sp = r["segments"][k[0]]
        if sp["type"] in ("clip", "still") and not is_art_canvas(sp):
            v[1].extend(panels(v[0], r["concept"]))     # the suncatcher itself (generated shots, not the real-artwork canvas)
    result = {"rule": __doc__.split("\n\n")[1], "zones": ZONES, "step_frames": STEP, "arms": {}}
    for aid, a in r["_arms"].items():
        prev, rows = None, []
        for c in sorted(a["caps"], key=lambda c: c["f0"]):
            st = {}
            for zn, zy in ZONES.items():
                bb = zone_bbox(K, c, zy)
                face_ov = prot_ov = eye_hits = 0
                worst = []
                edges = []
                for n in sample_frames(c):
                    e = next(e for e in a["tl"] if e["f0"] <= n < e["f1"])
                    k = (e["seg"], n - e["f0"])
                    rgb, prot = frames[k]
                    for f in fcache[k]:
                        ov = inter(f["box"], bb)
                        if ov > 0:
                            face_ov += ov
                            worst.append(round(n / K.FPS, 2))
                        if touches_eyes_mouth(f, bb):
                            eye_hits += 1
                    for pr in prot:
                        ov = inter(pr, bb)
                        if ov > 0:
                            prot_ov += ov
                            worst.append(round(n / K.FPS, 2))
                    x0, y0, x1, y1 = [int(round(v)) for v in bb]
                    g = cv2.cvtColor(rgb[max(0, y0):y1, max(0, x0):x1], cv2.COLOR_RGB2GRAY)
                    edges.append(float((cv2.Canny(g, 60, 160) > 0).mean()))
                st[zn] = dict(center_y=zy, bbox=[round(v) for v in bb], face_overlap_px=round(face_ov), protect_overlap_px=round(prot_ov),
                              eye_mouth_hits=eye_hits, edge_density=round(float(np.mean(edges)), 4),
                              overlap_times_s=sorted(set(worst))[:12])
            clear = [z for z in ZONES if st[z]["face_overlap_px"] == 0 and st[z]["protect_overlap_px"] == 0]
            if c.get("force_zone") in ZONES:   # per-card override with a reason (e.g. hair edge beats covering the product)
                pick = c["force_zone"]
                status = ("clear" if pick in clear else "FORCED: " + c.get("force_reason", "")) + \
                         ("" if st[pick]["eye_mouth_hits"] == 0 else ", TOUCHES EYES/MOUTH")
            elif clear:
                pick = min(clear, key=lambda z: st[z]["edge_density"] + (0.03 if prev and z != prev else 0))
                status = "clear"
            else:
                ok = [z for z in ZONES if st[z]["eye_mouth_hits"] == 0] or list(ZONES)
                pick = min(ok, key=lambda z: st[z]["face_overlap_px"] + st[z]["protect_overlap_px"])
                status = "FLAG: no clear zone; least overlap" + ("" if st[pick]["eye_mouth_hits"] == 0 else ", TOUCHES EYES/MOUTH")
            prev = pick
            rows.append(dict(lines=c["lines"], start_s=c["start_s"], end_s=c["end_s"], zone=pick, zone_center_y=ZONES[pick],
                             bbox=st[pick]["bbox"], status=status, samples=len(sample_frames(c)), candidates=st))
        result["arms"][aid] = rows
    out = sidecar(r["_path"])
    out.write_text(json.dumps(result, indent=1))
    for aid, rows in result["arms"].items():
        for row in rows:
            print(f"  {r['concept']} {aid} {row['start_s']:5.2f}-{row['end_s']:5.2f} {row['zone']:5s} {row['status']}  | {' / '.join(row['lines'])}")
    if debug_dir:
        debug_sheet(K, r, result, frames, fcache, Path(debug_dir))
    return result


def debug_sheet(K, r, result, frames, fcache, d):
    """one row per arm: middle sample of every card, faces (red), protect (blue), chosen zone box (green)."""
    from PIL import Image, ImageDraw
    d.mkdir(parents=True, exist_ok=True)
    for aid, rows in result["arms"].items():
        a = r["_arms"][aid]
        caps = sorted(a["caps"], key=lambda c: c["f0"])
        tiles = []
        for c, row in zip(caps, rows):
            for n in (c["f0"], (c["f0"] + c["f1"]) // 2, c["f1"] - 1):
                e = next(e for e in a["tl"] if e["f0"] <= n < e["f1"])
                k = (e["seg"], n - e["f0"])
                if k not in frames:
                    k = min((kk for kk in frames if kk[0] == e["seg"]), key=lambda kk: abs(kk[1] - k[1]))
                im = Image.fromarray(frames[k][0]).copy()
                dr = ImageDraw.Draw(im)
                for f in fcache[k]:
                    dr.rectangle(f["box"], outline=(255, 0, 0), width=8)
                for pr in frames[k][1]:
                    dr.rectangle(pr, outline=(0, 120, 255), width=8)
                dr.rectangle(row["bbox"], outline=(0, 255, 0), width=10)
                tiles.append(im.resize((144, 256)))
        sheet = Image.new("RGB", (144 * 9, 256 * ((len(tiles) + 8) // 9)), (0, 0, 0))
        for i, t in enumerate(tiles):
            sheet.paste(t, ((i % 9) * 144, (i // 9) * 256))
        sheet.save(d / f"{r['concept']}-{aid}-zones.jpg", quality=80)


def sidecar(recipe_path):
    p = Path(recipe_path).resolve()
    return p.parent / f"{p.stem}.caption-zones.json"


def apply(r):
    """set zone_center_y on every card from the sidecar (matched by lines + start)."""
    side = sidecar(r["_path"])
    if os.environ.get("CZ_DISABLE") == "1" or not side.exists():
        return r
    z = json.loads(side.read_text())["arms"]
    for aid, a in r["_arms"].items():
        m = {(tuple(row["lines"]), row["start_s"]): row["zone_center_y"] for row in z.get(aid, [])}
        for c in a["caps"]:
            zy = m.get((tuple(c["lines"]), c["start_s"]))
            if zy is None:
                raise RuntimeError(f"caption zones sidecar is stale: no zone for {c['lines']} @ {c['start_s']} (arm {aid}); run build")
            c["zone_center_y"] = zy
    return r


def install(K):
    if getattr(K, "_cz_installed", False):
        return
    K._cz_installed = True
    orig_load, orig_build = K.load_recipe, K.build

    def load_recipe(path):
        return apply(orig_load(path))

    def build(recipe_path, arms_sel=None, frames_sel=None, preview_dir=None):
        if frames_sel is None and preview_dir is None:
            print("caption zones:", recipe_path)
            res = assign(K, recipe_path, os.environ.get("CZ_DEBUG_DIR"))
        out = orig_build(recipe_path, arms_sel, frames_sel, preview_dir)
        if frames_sel is None and preview_dir is None:
            lay = Path(recipe_path).resolve().parent / "rough-captions-layout.json"
            d = json.loads(lay.read_text())
            d["_zones"] = {aid: [{k: row[k] for k in ("lines", "start_s", "end_s", "zone", "zone_center_y", "bbox", "status")}
                                 for row in rows] for aid, rows in res["arms"].items()}
            d["_zones_detail"] = sidecar(recipe_path).name + " (per-zone overlap stats per card)"
            lay.write_text(json.dumps(d, indent=1))
        return out

    K.load_recipe = load_recipe
    K.build = build
