#!/usr/bin/env python3
"""Write the view-2 (3/4 left) and view-3 (3/4 right) prompt files from an accepted view-1 image.

  python3 scripts/make_views_2_3.py <prompts-dir> <ID> <view1-url> "<who>" "<keep>" [aspect]

  ID     the view-1 file stem without the -V1/-1 suffix, e.g. C1 (writes C1-V2.json, C1-V3.json)
  who    e.g. "this woman", "this man", "this girl"
  keep   the 2-3 stable features + clothing, e.g. "silver-blonde low bun, heather-grey open cardigan over a navy top"

Image-prompt method: view 1 is the character reference, positive framing, every limb located.
"""
import json, os, sys

TURN = {
    "V2": ("three-quarter left view: head and shoulders turned about 45 degrees towards camera left, "
           "eyes following the turn, looking past the lens to the left"),
    "V3": ("three-quarter right view: head and shoulders turned about 45 degrees towards camera right, "
           "eyes following the turn, looking past the lens to the right"),
}


def main(a):
    if len(a) < 5:
        sys.exit(__doc__)
    d, ident, url, who, keep = a[:5]
    aspect = a[5] if len(a) > 5 else "2:3"
    for v, turn in TURN.items():
        prompt = (f"Use Image 1 as the character reference for {who}. Keep the face, age, skin, hair and clothing "
                  f"identical to Image 1: {keep}. Show a {turn}. Head-and-shoulders portrait to mid-chest, both arms "
                  f"relaxed down at the sides with the hands resting against the thighs below the frame. The same plain "
                  f"light-grey photo studio, soft window light from camera left, 85mm lens at eye level, shallow depth "
                  f"of field, realistic skin texture.")
        out = os.path.join(d, f"{ident}-{v}.json")
        json.dump({"prompt": prompt, "image_input": [url], "aspect_ratio": aspect,
                   "resolution": "2K", "output_format": "png"}, open(out, "w"))
        print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1:])
