#!/usr/local/bin/python3
"""Key-frame method step 7: fit each animated beat to its slot in the reference, join, add the reference audio.

  /usr/local/bin/python3 scripts/pipeline/assemble_beats.py <reference video> <out.mp4> <start s> \
      <beat1.mp4>:<slot s> <beat2.mp4>:<slot s> ... [--before <clip.mp4>:<slot s>] [--side-by-side <out_sbs.mp4>] [--size 1080:1920]

BOTSD renders whole seconds, so each beat is stretched or squeezed (setpts) to its slot, never padded. Beat N+1
starts on beat N's end frame, so its first frame is dropped. --before puts an already-made clip (e.g. clip 1) in front.
The audio is the reference's own from <start s> (or 0 with --before). No colour grade (phone-video swaps). Free.
"""
import os, subprocess, sys, tempfile


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True, check=True).stdout)


SIZE = "720:1280"


def fit(src, slot, out, skip):
    d = dur(src)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(skip), "-i", src, "-vf",
                    f"setpts=PTS*{slot}/({d}-{skip}),fps=30,scale={SIZE},setsar=1", "-t", str(slot), "-an",
                    "-c:v", "libx264", "-crf", "16", out], check=True)


def main():
    a = sys.argv[1:]
    if len(a) < 4:
        sys.exit(__doc__)
    ref, out, start = a[0], a[1], float(a[2])
    global SIZE
    sbs = a[a.index("--side-by-side") + 1] if "--side-by-side" in a else None
    # --size 1080:1920 keeps full-HD beats (owner 2026-12-27: the 1080 px B5 test was "correct already").
    if "--size" in a:
        SIZE = a[a.index("--size") + 1]
    before = a[a.index("--before") + 1] if "--before" in a else None
    skipargs = {i for k in ("--side-by-side", "--before", "--size") if k in a for i in (a.index(k), a.index(k) + 1)}
    beats = [x for i, x in enumerate(a[3:], 3) if i not in skipargs]
    tmp = tempfile.mkdtemp()
    parts = []
    if before:
        f, s = before.rsplit(":", 1)
        parts.append(os.path.join(tmp, "p0.mp4")); fit(f, float(s), parts[-1], 0)
    for n, b in enumerate(beats):
        f, s = b.rsplit(":", 1)
        parts.append(os.path.join(tmp, f"p{n + 1}.mp4")); fit(f, float(s), parts[-1], 0.034 if n else 0)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    a0 = 0 if before else start
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-ss", str(a0), "-i", ref,
                    "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-crf", "16", "-c:a", "aac", "-shortest", out], check=True)
    print("wrote", out, f"({dur(out):.2f} s)")
    if sbs:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a0), "-i", ref, "-i", out, "-filter_complex",
                        "[0:v]scale=540:960,setsar=1[a];[1:v]scale=540:960,setsar=1[b];[a][b]hstack", "-map", "1:a?",
                        "-shortest", "-c:v", "libx264", "-crf", "20", sbs], check=True)
        print("wrote", sbs)


if __name__ == "__main__":
    main()
