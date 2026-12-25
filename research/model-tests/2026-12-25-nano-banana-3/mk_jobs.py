"""Nano Banana 3 (BOTSD) test: same held-product job 3x at 2K (stability) + 1x at 4K.
Product: real Alex suncatcher image (Image 1). Cast: approved older man portrait (Image 2)."""
import json, os

d = os.path.dirname(os.path.abspath(__file__))
PROMPT = (
    "Using Image 1 as the exact suncatcher panel and Image 2 as the man, create a candid phone photo, medium shot: "
    "the man from Image 2 sits on the sofa of an ordinary family home, holding the stained-glass suncatcher panel from "
    "Image 1 upright on his cupped palms at chest height, turned at a side angle with its front toward his face, and "
    "looks down at it with a small, sad smile. Size: the panel is about as wide as his head, the same panel, design, "
    "black frame, spiral corners and the name exactly as in Image 1. No chain. fingers around its lower edge, same light on "
    "hands and panel. Room: plain off-white walls, a beige sofa, everyday clutter, flat window daylight, neutral "
    "colours. natural skin texture, visible pores and fine wrinkles. The same soft, slightly grainy phone-photo look. "
    "No other text."
)
runs = [("2k-a", "2k"), ("2k-b", "2k"), ("2k-c", "2k"), ("4k", "4k")]
for name, res in runs:
    json.dump({"kind": "image", "model": "nano-banana-3", "ratio": "9:16", "resolution": res, "prompt": PROMPT,
               "images": ["@file:product-alex-german-shepherd.png", "@file:owner-front.jpg"]},
              open(os.path.join(d, "job-%s.json" % name), "w"), indent=1)
runner = "python3 ~/.claude/skills/" + "botsd/scripts/botsd.py"
cmd = " & ".join("%s run job-%s.json out-%s.png > log-%s.txt 2>&1" % (runner, n, n, n) for n, _ in runs)
open(os.path.join(d, "paste.txt"), "w").write("! cd %s && (%s & wait) && tail -n1 log-*.txt && open ." % (d, cmd))
print("words", len(PROMPT.split()))
