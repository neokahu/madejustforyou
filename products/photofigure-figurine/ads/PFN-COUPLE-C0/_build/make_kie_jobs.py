#!/usr/bin/env python3
"""Write the kie.ai nano-banana-pro (2K) job files for the v3 finish. Writes JSON only; runs nothing.

Held shots (owner 2026-12-22: "figure looking too fake, like pasting into image"): ONE pass, real figure = Image 1,
the shot's empty-palm scene = Image 2 (people, room, framing), her portrait = Image 3; HELD_LINE word for word.
Table/box shots (CP-3b, CP-7): the red-box place jobs already written, converted to the kie format.
Band fixes (CP-3a, CPB-1a, CPB-1b): the PlenxAI -r1 jobs converted.
"""
import json, os, sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(B, *[".."] * 4, "scripts", "pipeline"))
import pipeline  # noqa: E402

R = "products/photofigure-figurine/ads/PFN-COUPLE-C0/"
SKIN = pipeline.SKIN_LINE
HELD = pipeline.HELD_LINE
sl = json.load(open(os.path.join(B, "shotlist.json")))
S = {s["id"]: s for s in sl["shots"] + sl["arm_b"]["shots"]}


def kie(shot, prompt, refs, name, method=None):
    j = {"kind": "image", "model": "nano-banana-pro", "shot": shot,
         "input": {"prompt": prompt, "image_input": ["@file:" + r for r in refs], "aspect_ratio": "9:16",
                   "resolution": "2K", "output_format": "png"}}
    if method:
        j["method"] = method
    p = os.path.join(B, "_build", name)
    json.dump(j, open(p, "w"), indent=1, ensure_ascii=False)
    print(name, len(prompt.split()), "words")


HELD_SCENE = {"CPA-1a": "she sits beside him at the left edge, three-quarter on her, eyes wet, left fingertips at her lips",
              "CP-4": "her left hand holds the small wooden photo frame beside the figurine, her face soft behind",
              "CP-5": "over his left shoulder, her eyes wet, left fingertips at her lips, looking up at him",
              "CP-6": "seen over her right shoulder"}
for sid, scene in HELD_SCENE.items():
    s = S[sid]
    p = (f"Using Image 1 as the exact figurine (unchanged painted resin statue, never real people) and Image 2 as the "
         f"scene and both people, Image 3 as her face, create one real vertical photo: {scene}. "
         f"Staging: {s['staging']}. Size: {s['size']}. {HELD} Light: {s['light']}. "
         f"Pink cardigan on her, charcoal sweater on him. {SKIN}. No text.")
    kie(sid, p, [R + "refs/couple-figure-front-1280.jpg", R + f"refs/SC-{sid}-1280.jpg", R + "refs/CAST-HER-front-1280.jpg"],
        f"FF-{sid}-v3-kie.json")

for src, sid in [("FF-CP-7-v3-s2-r1.json", "CP-7"), ("FF-CP-3b-v3-s2-r1.json", "CP-3b"),
                 ("FF-CP-3a-v3-s1-r1.json", "CP-3a"), ("FF-CPB-1a-v3-s1-r1.json", "CPB-1a"), ("FF-CPB-1b-v3-s1-r1.json", "CPB-1b")]:
    j = json.load(open(os.path.join(B, "_build", src)))
    prompt = j["prompt"]
    for k in ("staging", "size", "light"):  # refresh locked lines from shotlist.json
        pass
    kie(sid, prompt, [r.replace("@file:", "") for r in j["reference_images"]], src.replace(".json", "-k.json"), j.get("method"))
