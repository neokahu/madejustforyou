#!/usr/local/bin/python3
"""Find the real cut points of a source video for a video-to-video swap, and split it into clips.

Owner 2026-12-23: "the cut not a fix number 0 or 4 or 12 or 15. must base on the actual video".

  python3 ~/.claude/skills/keyframe-swap/scripts/v2v_cuts.py <build>                          propose cuts (free, ~1 s)
  python3 ~/.claude/skills/keyframe-swap/scripts/v2v_cuts.py <build> --owner-cuts "0-24,24-end" "<owner's words>"
  python3 ~/.claude/skills/keyframe-swap/scripts/v2v_cuts.py <build> --merge C1,C2 "<owner's words>"
  python3 ~/.claude/skills/keyframe-swap/scripts/v2v_cuts.py <build> --split                  after the owner's v2v-cut go
  python3 ~/.claude/skills/keyframe-swap/scripts/v2v_cuts.py <video.mp4> <work folder> [...]   without a pipeline build

The source is the build's reference video (PIPELINE.json "ref"). Finds:
- hard cuts: one frame-to-frame change far above the video's normal motion;
- dissolves: frames that are the blend of the frames on either side (handheld motion and whip-pans are not);
- stills: 1 s or more with almost no change.
Writes <build>/_build/CUTS.json ("detected_clips", and "clips" = what the swap jobs use) and <build>/qa/CUTS-SHEET.jpg
(red = cut, orange = dissolve, blue = still). --split writes <build>/refs/video/C<n>.mp4, one per clip.
Rewritten 2026-12-24 after the Desktop wipe.
"""
import io, json, os, subprocess, sys

from PIL import Image, ImageChops, ImageDraw, ImageStat

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def probe(video):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=r_frame_rate:format=duration", "-of", "json", video],
                                  capture_output=True, text=True, check=True).stdout)
    n, d = j["streams"][0]["r_frame_rate"].split("/")
    return float(n) / float(d), float(j["format"]["duration"])


def frames(video, fps):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", f"fps={fps},scale=64:114,format=gray",
                          "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    size = 64 * 114
    return [Image.frombytes("L", (64, 114), raw[i:i + size]) for i in range(0, len(raw) - size + 1, size)]


def diff(a, b):
    return ImageStat.Stat(ImageChops.difference(a, b)).mean[0]


def detect(video):
    fps, dur = probe(video)
    fs = frames(video, fps)
    d = [diff(fs[i - 1], fs[i]) for i in range(1, len(fs))]
    med = sorted(d)[len(d) // 2] if d else 0
    hard, dis, still = [], [], []
    for i, v in enumerate(d, 1):
        if v > max(12.0, 6 * med) and (i < 2 or d[i - 2] < v / 3) and (i >= len(d) or d[i] < v / 3):
            hard.append(round(i / fps, 3))
    # dissolve: frame i is close to the 50/50 blend of i-k and i+k, while i-k and i+k differ a lot
    k = 4
    run = []
    for i in range(k, len(fs) - k):
        a, b = fs[i - k], fs[i + k]
        ab = diff(a, b)
        blend = diff(fs[i], Image.blend(a, b, 0.5))
        if ab > max(8.0, 4 * med) and blend < ab / 4:
            run.append(i)
        elif run:
            if len(run) >= 3:
                dis.append([round(run[0] / fps, 3), round(run[-1] / fps, 3)])
            run = []
    s0 = None
    for i, v in enumerate(d, 1):
        if v < 0.4:
            s0 = s0 if s0 is not None else i
        else:
            if s0 is not None and (i - s0) / fps >= 1.0:
                still.append([round(s0 / fps, 3), round(i / fps, 3)])
            s0 = None
    edges = sorted([(t, t) for t in hard] + [tuple(x) for x in dis])
    clips, t0 = [], 0.0
    for a, b in edges:
        if a - t0 > 0.02:
            clips.append([round(t0, 3), round(a, 3)])
        t0 = b
    if dur - t0 > 0.02:
        clips.append([round(t0, 3), round(dur, 3)])
    det = []
    for n, (a, b) in enumerate(clips, 1):
        c = {"id": f"C{n}", "time": [a, b], "seconds": round(b - a, 2)}
        if b - a < 4:
            c["sd26"] = "under 4 s: slow to 4 s for the edit, speed back at assembly"
        det.append(c)
    return {"fps": fps, "duration": round(dur, 3), "frames": len(fs), "hard_cuts": hard, "dissolves": dis,
            "stills": still, "detected_clips": det}


def sheet(video, cuts, out):
    dur = cuts["duration"]
    n = min(40, max(8, int(dur * 2)))
    W, H = 120, 213
    cols = 10
    img = Image.new("RGB", (cols * W, ((n + cols - 1) // cols) * (H + 16)), "white")
    dr = ImageDraw.Draw(img)
    for i in range(n):
        t = dur * i / n
        png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", video, "-frames:v", "1", "-vf",
                              f"scale={W}:{H}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
        if not png:
            continue
        x, y = (i % cols) * W, (i // cols) * (H + 16)
        img.paste(Image.open(io.BytesIO(png)).convert("RGB"), (x, y + 16))
        col = "black"
        if any(abs(t - h) < dur / n for h in cuts["hard_cuts"]):
            col = "red"
        elif any(a - dur / n < t < b + dur / n for a, b in cuts["dissolves"]):
            col = "orange"
        elif any(a <= t <= b for a, b in cuts["stills"]):
            col = "blue"
        dr.rectangle([x, y, x + W - 1, y + 15], fill=col)
        dr.text((x + 3, y + 2), f"{t:.2f}s", fill="white")
    img.save(out, quality=85)


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0].lower().endswith((".mp4", ".mov")) and len(a) > 1:
        # standalone: <video> <work folder>; the person running it is the owner's gate
        video, build = os.path.abspath(a[0]), os.path.abspath(a[1])
        a = a[1:]
        os.makedirs(build, exist_ok=True)
        st = {"owner_go": {"v2v-cut": {"words": "standalone run"}}}
    else:
        build = os.path.abspath(a[0])
        st = json.load(open(os.path.join(build, "PIPELINE.json")))
        video = st.get("ref") or ""
        video = video if os.path.isabs(video) else os.path.join(REPO, video)
        if not os.path.isfile(video):
            video = os.path.join(build, st.get("ref") or "")
    cf = os.path.join(build, "_build", "CUTS.json")
    os.makedirs(os.path.dirname(cf), exist_ok=True)
    os.makedirs(os.path.join(build, "qa"), exist_ok=True)
    if "--split" in a:
        if "v2v-cut" not in (st.get("owner_go") or {}):
            sys.exit("REFUSED: the owner has not approved the cut: pipeline.py owner-go <build> \"<words>\" --key v2v-cut")
        cuts = json.load(open(cf))
        os.makedirs(os.path.join(build, "refs", "video"), exist_ok=True)
        for c in cuts["clips"]:
            out = os.path.join(build, "refs", "video", f"{c['id']}.mp4")
            t0, t1 = c["time"]
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-i", video, "-t", str(t1 - t0), "-c:v",
                            "libx264", "-crf", "28", "-vf", "scale=576:-2", "-c:a", "aac", out], check=True)
            print("wrote", out)
        return
    if "--owner-cuts" in a:
        cuts = json.load(open(cf))
        spec, words = a[a.index("--owner-cuts") + 1], a[a.index("--owner-cuts") + 2]
        clips = []
        for n, part in enumerate(spec.split(","), 1):
            s, e = part.split("-")
            e = cuts["duration"] if e.strip() == "end" else float(e)
            clips.append({"id": f"C{n}", "time": [float(s), round(e, 3)], "seconds": round(e - float(s), 2),
                          "owner_cut": "owner-request: " + words})
        cuts["clips"] = clips
    elif "--merge" in a:
        cuts = json.load(open(cf))
        ids, words = a[a.index("--merge") + 1].split(","), a[a.index("--merge") + 2]
        cl = cuts["clips"]
        sel = [c for c in cl if c["id"] in ids]
        m = {"id": "+".join(ids), "time": [sel[0]["time"][0], sel[-1]["time"][1]],
             "seconds": round(sel[-1]["time"][1] - sel[0]["time"][0], 2), "owner_merge": "owner-request: " + words}
        i = cl.index(sel[0])
        cuts["clips"] = cl[:i] + [m] + [c for c in cl[i:] if c["id"] not in ids]
    else:
        cuts = detect(video)
        cuts["video"] = os.path.relpath(video, REPO)
        cuts["clips"] = cuts["detected_clips"]
    json.dump(cuts, open(cf, "w"), indent=1)
    sheet(video, cuts, os.path.join(build, "qa", "CUTS-SHEET.jpg"))
    for c in cuts["clips"]:
        print(f"{c['id']}: {c['time'][0]:.2f}-{c['time'][1]:.2f} s ({c['seconds']} s)")
    print("wrote", cf, "and qa/CUTS-SHEET.jpg: show the sheet to the owner, get the v2v-cut go")


if __name__ == "__main__":
    main()
