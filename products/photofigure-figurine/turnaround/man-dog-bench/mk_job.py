"""Product turnaround of the man-dog-bench figurine: one slow 360 turntable clip on BOTSD Seedance 2.0 Mini 1080p
(routing table: product angle views = Seedance 2.0 Mini orbit, then stills pulled from the clip)."""
import json, os

d = os.path.dirname(os.path.abspath(__file__))
PROMPT = (
    "Shot 1: locked camera, product turntable. The hand-painted resin figurine from @image1 (an older man in a navy "
    "cardigan sitting on a small wooden bench, his arm around a seated German Shepherd, on a round white base) stands "
    "on a turntable against the same plain warm beige background and slowly rotates one full turn, 360 degrees, at an "
    "even speed: front, three-quarter, side, back, other side, back to front. Soft even studio light, a soft shadow "
    "under the base. The figurine itself keeps exactly the same shape, size and paint the whole time: no growing, no "
    "morphing; only the turntable moves it. Matte hand-painted resin finish, never turning into real people or a real "
    "dog. The whole figurine and base stay in view, centred. No text."
)
json.dump({"model": "sd20minihd", "seconds": 10, "ratio": "1:1", "resolution": "original", "prompt": PROMPT,
           "images": ["@file:figure-front.png"]}, open(os.path.join(d, "job-turntable.json"), "w"), indent=1)
runner = "python3 ~/.claude/skills/" + "botsd/scripts/botsd.py run"
open(os.path.join(d, "paste.txt"), "w").write(
    "! cd %s && %s job-turntable.json turntable.mp4 && open turntable.mp4" % (d, runner))
print("words", len(PROMPT.split()))
