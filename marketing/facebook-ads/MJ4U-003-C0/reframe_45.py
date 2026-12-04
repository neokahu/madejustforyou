#!/usr/bin/env python3
"""4:5 (1080x1350) versions of the approved MJ4U-003 C0 cuts, re-framed per shot (CRITERIA E2/E21/E62/E72).

Same recipe, same clips, same moves, same music as the 9:16 cut: each body frame is rendered caption-free through
the concept's own builder (rough_<k>_plenx.py, imported so all its patches apply), then cropped to a 1350-tall window.
  * Crop: ONE fixed window per shot (no jump inside a shot). Faces (YuNet), dogs/cats (YOLOX), the suncatcher (SIFT
    match of designs/<K>.png) and the segment's caption_protect rects are sampled every 6 frames; the window keeps the
    most of them (face cores weigh most), then captions are re-placed and the crop re-optimised with the captions in
    (3 rounds).
  * Captions: same cards, same timing, same house style; each card sits in TOP (box top y 80) or LOWER (box bottom
    y 1200: >=10 % bottom clear on 4:5) of the cropped frame, whichever touches no face/dog/panel (else least overlap,
    flagged). "force_zone_45" on a card overrides.
  * End card: rendered natively at 1080x1350 with the concept's own end-card builder and a 4:5 layout (EC45 below):
    same text, logo pill, real design, push-in.
Writes <cuts>/<K>-<arm>-plenx-35s-4x5.mp4, a crop/zone report <recipe stem>.reframe45.json next to the recipe, and a
QA sheet <cut>-contact.jpg.

  PY=~/.local/share/rea-video/.venv/bin/python3
  $PY marketing/facebook-ads/MJ4U-003-C0/reframe_45.py K09 [build|plan|sheet]
"""
import importlib.util, json, os, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
W, H45 = 1080, 1350
TOP_Y, BOTTOM_Y = 80, 1200          # caption box top (TOP zone) / box bottom (LOWER zone), 4:5 px
STEP = 6
EC45 = {"text_center_y": 150, "logo_center_y": 262, "fg_w": 1000, "panel_c_out": [540, 830]}
WRAPPERS = {"K01": ("K01/plenx-build/rough_k01_plenx.py", {}),
            "K03": ("K03/plenx-build/rough_k03_plenx.py", {}),
            "K06": ("K06/plenx-build/rough_k06_plenx.py", {"PLENX_RECIPE": "plenx-recipe-35s.json"}),
            "K09": ("K09/plenx-build/rough_k09_plenx.py", {}),
            "K11": ("K11/plenx-build/rough_k11_plenx.py", {}),
            "K21": ("K21/plenx-build/rough_k21_plenx.py", {})}
# cost of cutting a box out of the 4:5 window (fraction outside) / of a caption box over it (fraction of the card)
WEIGHT = {"core": 20.0, "face": 6.0, "head": 1.5, "animal": 3.0, "panel": 5.0, "protect": 4.0}
OVW = {"core": 20.0, "face": 1.5, "head": 1.0, "animal": 2.0, "panel": 3.0, "protect": 3.0}
FACE_SURE = 0.85    # YuNet score; below = a head seen from behind or a false hit (K09 S3 hair 0.74): low weight, no core


def load_wrapper(concept):
    rel, env = WRAPPERS[concept]
    os.environ.update(env)
    spec = importlib.util.spec_from_file_location(f"wrap_{concept}", HERE / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    _cz = importlib.util.spec_from_file_location("caption_zones", HERE / "caption_zones.py")
    CZ = importlib.util.module_from_spec(_cz); _cz.loader.exec_module(CZ)
    return m, m.K, m.RECIPE, CZ


# ---------------------------------------------------------------- geometry
def area(b):
    return max(0.0, b[2] - b[0]) * max(0.0, b[3] - b[1])


def cut_frac(b, y0):
    """fraction of box b (9:16 px) outside the window rows y0..y0+H45"""
    a = area(b)
    if a <= 0:
        return 0.0
    inside = max(0.0, min(b[3], y0 + H45) - max(b[1], y0)) * max(0.0, b[2] - b[0])
    return 1.0 - inside / a


def shift(b, y0):
    return (b[0], b[1] - y0, b[2], b[3] - y0)


# ---------------------------------------------------------------- detection
def detect(K, CZ, r, segs_needed):
    """{(sid, li): [(kind, box)]} for sample frames of every non-endcard segment (9:16 output px)."""
    CZ.CONCEPT[0] = r["concept"]
    lens = K.seg_lengths(r)
    out = {}
    for sid in segs_needed:
        sp = r["segments"][sid]
        if sp["type"] == "endcard":
            continue
        seg = K.Segment(sid, sp, lens[sid])
        if seg.type != "slate":
            seg.load()
        for li in sorted(set(range(0, lens[sid], STEP)) | {lens[sid] - 1}):
            rgb = np.array(seg.render(li).convert("RGB"))
            obj = []
            for f in CZ.faces(rgb):
                obj += [("face", f["box"]), ("core", f["core"])] if f["score"] >= FACE_SURE else [("head", f["box"])]
            obj += [("animal", a[:4]) for a in CZ.animals(rgb)]
            if sp["type"] in ("clip", "still") and not CZ.is_art_canvas(sp):
                obj += [("panel", p) for p in CZ.panels(rgb, r["concept"])]
            obj += [("protect", p) for p in CZ.protect_rects(seg, li)]
            out[(sid, li)] = obj
        seg.unload()
        print(f"  detected {sid}: {sum(1 for k in out if k[0] == sid)} samples", flush=True)
    return out


def card_box(K, c, zone, seg=None):
    size = c.get("size", K.SHARED["caption"]["size"])
    _, bb = K.text_block(c["lines"], size, 600)
    h = bb[3] - bb[1]
    if seg is not None and seg in c.get("seg_center_y_45", {}):    # override: this card's centre on one shot
        cy = c["seg_center_y_45"][seg]
    elif zone == "MID":       # override only: explicit centre (4:5 px), for a shot with no clear strip
        cy = c["center_y_45"]
    else:
        cy = c.get("top_y_45", TOP_Y) + h / 2 if zone == "TOP" else BOTTOM_Y - h / 2
    return cy, (bb[0] - 6, cy - h / 2 - 6, bb[2] + 6, cy + h / 2 + 6)


# ---------------------------------------------------------------- plan
def overrides(r):
    """<recipe stem>.reframe45-overrides.json, set from QA of the 4:5 sheet when detection is not enough:
      {"crop_y0": {"S6": 225, ...},                         fixed window for a shot (9:16 px, 0..570)
       "zone": [{"start_s": 7.6, "zone": "TOP", "arm": "B"?, "reason": "..."}],   force a card's zone
       "protect": {"S3": [[x0, y0, x1, y1], ...]},          extra protected rects (9:16 output px), e.g. a wrapped panel
       "notes": "..."}"""
    p = Path(r["_path"]).with_name(Path(r["_path"]).stem + ".reframe45-overrides.json")
    return json.loads(p.read_text()) if p.exists() else {}


def apply_moves(r):
    """overrides "move": {"S2": {...}} replaces a segment's edit move for the 4:5 only (e.g. a smaller push-in so more
    of the source fits the shorter frame)."""
    for sid, mv in overrides(r).get("move", {}).items():
        r["segments"][sid]["move"] = mv
    return r


def plan(K, CZ, r):
    """crop y0 per segment + zone per card (per arm)."""
    ov = overrides(r)
    for aid, a in r["_arms"].items():
        for c in a["caps"]:
            for z in ov.get("zone", []):
                if abs(z["start_s"] - c["start_s"]) < 1e-6 and z.get("arm", aid) == aid:
                    c["force_zone_45"] = z["zone"]
                    for k in ("center_y", "top_y", "seg_center_y"):
                        if k in z:
                            c[k + "_45"] = z[k]
    lens = K.seg_lengths(r)
    segs = [s for s in lens if r["segments"][s]["type"] != "endcard"]
    cache = Path(r["_path"]).with_name(Path(r["_path"]).stem + ".reframe45-det.json")
    key = K.sha256(r["_path"]) + "v2" + json.dumps(ov.get("move", {}), sort_keys=True)
    if cache.exists() and json.loads(cache.read_text())["key"] == key:
        det = {(k.split("|")[0], int(k.split("|")[1])): [tuple(x) for x in v] for k, v in json.loads(cache.read_text())["det"].items()}
    else:
        det = detect(K, CZ, r, segs)
        cache.write_text(json.dumps({"key": key, "det": {f"{k[0]}|{k[1]}": [[kind, list(map(float, b))] for kind, b in v] for k, v in det.items()}}))
    for sid, rects in ov.get("protect", {}).items():
        for k in [k for k in det if k[0] == sid]:
            det[k] = list(det[k]) + [("protect", tuple(b)) for b in rects]
    samples = {s: sorted(li for (sid, li) in det if sid == s) for s in segs}
    cands = list(range(0, 1920 - H45 + 1, 15))

    def seg_cost(sid, y0, cards):
        """cards: [(card_box_45, f0_local, f1_local)] active on this segment"""
        cost = 0.0
        for li in samples[sid]:
            for kind, b in det[(sid, li)]:
                cost += WEIGHT[kind] * cut_frac(b, y0)
                for cb, a0, a1 in cards:
                    if a0 <= li < a1:
                        ov = CZ.inter(shift(b, y0), cb) / max(1.0, area(cb))
                        cost += OVW[kind] * ov
        return cost / max(1, len(samples[sid])) + 0.02 * abs(y0 - (1920 - H45) / 2) / 285

    out = {"crop_y0": {}, "arms": {}}
    cards_all = [(aid, c) for aid, a in r["_arms"].items() for c in a["caps"]]
    # start from the approved 9:16 zone of each card (caption-zones sidecar: 360 = TOP, 1410 = LOWER)
    zones = {(aid, cap_id(c)): c.get("force_zone_45") or ("TOP" if c.get("zone_center_y", 1410) < 960 else "LOWER")
             for aid, c in cards_all}

    def seg_cards(s, zs):
        cards = []
        for aid, a in r["_arms"].items():
            for e in a["tl"]:
                if e["seg"] != s:
                    continue
                for c in a["caps"]:
                    lo, hi = max(c["f0"], e["f0"]), min(c["f1"], e["f1"])
                    if lo < hi:
                        cards.append((card_box(K, c, zs[(aid, cap_id(c))], s)[1], lo - e["f0"], hi - e["f0"]))
        return cards

    def best_crop(s, zs):
        cc = seg_cards(s, zs)
        v = min([ov["crop_y0"][s]] if s in ov.get("crop_y0", {}) else cands, key=lambda v: seg_cost(s, v, cc))
        return v, seg_cost(s, v, cc)

    def card_segs(aid, c):
        return {e["seg"] for e in r["_arms"][aid]["tl"] if e["seg"] in samples and max(c["f0"], e["f0"]) < min(c["f1"], e["f1"])}

    for _ in range(3):
        changed = False
        for aid, c in sorted(cards_all, key=lambda x: x[1]["f0"]):
            if c.get("force_zone_45"):
                continue
            k = (aid, cap_id(c))
            ss = card_segs(aid, c)
            cur = sum(best_crop(s, zones)[1] for s in ss)
            alt = dict(zones)
            alt[k] = "LOWER" if zones[k] == "TOP" else "TOP"
            if sum(best_crop(s, alt)[1] for s in ss) + 0.05 < cur:
                zones, changed = alt, True
        if not changed:
            break
    y = {s: best_crop(s, zones)[0] for s in segs}

    def touch(aid, c):
        t = 0.0
        for e in r["_arms"][aid]["tl"]:
            lo, hi = max(c["f0"], e["f0"]), min(c["f1"], e["f1"])
            if lo >= hi or e["seg"] not in samples:
                continue
            _, cb = card_box(K, c, zones[(aid, cap_id(c))], e["seg"])
            for li in samples[e["seg"]]:
                if lo <= e["f0"] + li < hi:
                    t += sum(CZ.inter(shift(b, y[e["seg"]]), cb) for kind, b in det[(e["seg"], li)] if kind != "protect")
        return t
    zones = {k: (v, None) for k, v in zones.items()}
    for aid, c in cards_all:
        zones[(aid, cap_id(c))] = (zones[(aid, cap_id(c))][0], touch(aid, c))
    out["crop_y0"] = y
    for aid, a in r["_arms"].items():
        out["arms"][aid] = [dict(lines=c["lines"], start_s=c["start_s"], end_s=c["end_s"],
                                 zone=zones[(aid, cap_id(c))][0],
                                 status="clear" if zones[(aid, cap_id(c))][1] == 0 else f"FLAG: overlap {zones[(aid, cap_id(c))][1]:.0f} px2")
                            for c in sorted(a["caps"], key=lambda c: c["f0"])]
    out["cut"] = {s: round(max([cut_frac(b, y[s]) for li in samples[s] for k, b in det[(s, li)] if k in ("core", "face", "panel")] or [0]), 3)
                  for s in segs}
    return out


def det_segs(det):
    return {k[0] for k in det}


def cap_id(c):
    return (tuple(c["lines"]), c["start_s"])


# ---------------------------------------------------------------- end card
def endcard45(m, K, r):
    R = m.R
    orig_ec, orig_ef, orig_wh = dict(R.EC), R.endcard_file, (K.W, K.H)
    R.EC = dict(R.EC, **EC45)
    R.endcard_file = lambda: Path(str(orig_ef()).replace("1080x1920", "1080x1350"))
    K.W, K.H = W, H45
    try:
        path = K.build_endcard((r.get("endcard") or {}).get("render"))
    finally:
        R.EC, R.endcard_file = orig_ec, orig_ef
        K.W, K.H = orig_wh
    return Path(path)


# ---------------------------------------------------------------- build
def out_name(K, r, arm):
    p = K.out_name(r, arm)
    return p.with_name(p.stem + "-4x5.mp4")


def build(concept):
    m, K, RECIPE, CZ = load_wrapper(concept)
    r = apply_moves(K.load_recipe(RECIPE))
    side = RECIPE.with_name(RECIPE.stem + ".reframe45.json")
    p = plan(K, CZ, r)
    side.write_text(json.dumps(p, indent=1))
    print_plan(p)
    ec = endcard45(m, K, r)
    lens = K.seg_lengths(r)
    zone_of = {(aid, tuple(x["lines"]), x["start_s"]): x["zone"] for aid, rows in p["arms"].items() for x in rows}
    music = K.music_path(K.NFR / K.FPS)
    enc = K.SHARED["encode"]
    for aid, a in r["_arms"].items():
        layers = {}

        def layer(c, seg):
            zn = zone_of[(aid, tuple(c["lines"]), c["start_s"])]
            cy, _ = card_box(K, c, zn, seg)
            if cy not in layers.setdefault(cap_id(c), {}):
                lay, _ = K.text_block(c["lines"], c.get("size", K.SHARED["caption"]["size"]), cy)
                layers[cap_id(c)][cy] = lay.crop((0, 0, W, H45))
            return layers[cap_id(c)][cy]
        keyf = sorted({e["f0"] for e in a["tl"]} | {c["f0"] for c in a["caps"]} | {c["f1"] for c in a["caps"]})
        dst = out_name(K, r, a)
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H45}", "-r", str(K.FPS), "-i", "-",
               "-i", str(music), "-map", "0:v", "-map", "1:a",
               "-c:v", "libx264", "-preset", enc["preset"], "-qp", str(enc["qp"]), "-profile:v", "high",
               "-pix_fmt", "yuv420p", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
               "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv",
               "-x264-params", f"keyint={enc['gop']}:min-keyint={enc['gop']}:scenecut=0:open-gop=0:bframes=0",
               "-force_key_frames", "expr:" + "+".join(f"eq(n,{k})" for k in keyf if k < K.NFR),
               "-c:a", "aac", "-b:a", enc["audio_bitrate"], "-ar", str(enc["audio_rate"]), "-ac", "2",
               "-frames:v", str(K.NFR), "-t", f"{K.NFR / K.FPS:.3f}", "-use_editlist", "0", "-movflags", "+faststart", str(dst)]
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for e in a["tl"]:
            sp = r["segments"][e["seg"]]
            n = e["f1"] - e["f0"]
            if sp["type"] == "endcard":
                frames = K.decode_frames(ec, list(range(n)))
                if any(c["f0"] < e["f1"] and c["f1"] > e["f0"] for c in a["caps"]):
                    sys.exit("caption over the end card: not handled")
                for i in range(n):
                    pr.stdin.write(frames[i].convert("RGB").tobytes())
                continue
            seg = K.Segment(e["seg"], sp, lens[e["seg"]])
            if seg.type != "slate":
                seg.load()
            y0 = p["crop_y0"][e["seg"]]
            for li in range(n):
                fn = e["f0"] + li
                fr = seg.render(li).crop((0, y0, W, y0 + H45))
                for c in a["caps"]:
                    if c["f0"] <= fn < c["f1"]:
                        fr.alpha_composite(layer(c, e["seg"]))
                pr.stdin.write(fr.convert("RGB").tobytes())
            seg.unload()
            print(f"  {aid} {e['seg']} y0={y0}", flush=True)
        pr.stdin.close()
        if pr.wait() != 0:
            sys.exit("encode failed")
        print("wrote", dst)
        sheet(K, dst)


def print_plan(p):
    print("crop y0 per shot (0..570, 285 = centre):", p["crop_y0"])
    print("max face/panel cut per shot:", p["cut"])
    for aid, rows in p["arms"].items():
        for x in rows:
            print(f"  {aid} {x['start_s']:5.2f}-{x['end_s']:5.2f} {x['zone']:5s} {x['status']} | {' / '.join(x['lines'])}")


def sheet(K, path, step=1.0):
    n_tot = K.NFR
    picks = [n for n in sorted(set([round(i * step * K.FPS) for i in range(int(n_tot / K.FPS / step) + 1)] + [n_tot - 1])) if n < n_tot]
    tw, th = 216, 270
    sel = "+".join(f"eq(n\\,{n})" for n in picks)
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"select={sel},scale={tw}:{th}", "-fps_mode", "passthrough",
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    cols = 9
    rows = (len(picks) + cols - 1) // cols
    sh = Image.new("RGB", (cols * tw, rows * (th + 24)), (20, 20, 20))
    for i, n in enumerate(picks):
        buf = pr.stdout.read(tw * th * 3)
        x, y = (i % cols) * tw, (i // cols) * (th + 24)
        sh.paste(Image.frombuffer("RGB", (tw, th), buf, "raw", "RGB", 0, 1).copy(), (x, y))
        ImageDraw.Draw(sh).text((x + 6, y + th + 4), f"{n / K.FPS:5.2f}s", font=K.font(K.SHARED["caption"]["font"], 15), fill=(255, 230, 120))
    pr.wait()
    out = Path(path).with_name(Path(path).stem + "-contact.jpg")
    sh.save(out, quality=86)
    print("sheet", out)


if __name__ == "__main__":
    concept = sys.argv[1] if len(sys.argv) > 1 else ""
    cmd = sys.argv[2] if len(sys.argv) > 2 else "build"
    if concept not in WRAPPERS:
        sys.exit(__doc__)
    if cmd == "build":
        build(concept)
    elif cmd == "plan":
        m, K, RECIPE, CZ = load_wrapper(concept)
        print_plan(plan(K, CZ, apply_moves(K.load_recipe(RECIPE))))
    elif cmd == "sheet":
        m, K, RECIPE, CZ = load_wrapper(concept)
        r = K.load_recipe(RECIPE)
        for a in r["_arms"].values():
            sheet(K, out_name(K, r, a))
