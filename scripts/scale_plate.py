#!/usr/local/bin/python3
"""Scale-plate method (adapters/README.md routing table, "Scale plate" row; tested in MJ4U-003-C0/_SCALE-TEST/).

  empty  <plate_url> <out.json> "<what to remove>" "<what to keep>" <aspect>
         Nano Banana Pro edit prompt that removes the product from an existing plate (the empty scene).
  box    <empty.png> <marked.png> <x0> <y0> <x1> <y1>
         Draw the red placement box at the measured true size (pixels of the empty scene).
  place  <marked_url> <panel_url> <out.json> "<how it sits>" "<what to keep>" <aspect>
         Seedream 5 Pro i2i prompt: put the product from Image 2 exactly inside the red box.
"""
import json, sys


def empty(a):
    url, out, remove, keep, aspect = a
    p = (f"Using Image 1 as the background and composition reference, edit it: remove {remove}, and fill that area with what "
         f"would naturally be behind it in the same scene. Keep everything else in Image 1 unchanged: {keep}.")
    json.dump({"prompt": p, "image_input": [url], "aspect_ratio": aspect, "resolution": "2K", "output_format": "png"},
              open(out, "w"))


def box(a):
    from PIL import Image, ImageDraw
    src, out, *xy = a
    im = Image.open(src).convert("RGB")
    ImageDraw.Draw(im).rectangle(tuple(int(v) for v in xy), outline=(255, 0, 0), width=6)
    im.save(out)


def place(a):
    marked, panel, out, sits, keep, aspect = a
    p = ("Use Image 1 as the background and composition reference and Image 2 as the structure and texture reference for the suncatcher. "
         f"Place the suncatcher from Image 2 exactly inside the red rectangle in Image 1, filling the rectangle edge to edge and no larger: {sits}. "
         f"Remove the red rectangle. Keep everything else in Image 1 unchanged: {keep}.")
    json.dump({"prompt": p, "image_urls": [marked, panel], "aspect_ratio": aspect, "quality": "high", "output_format": "png"},
              open(out, "w"))


if __name__ == "__main__":
    cmd, *rest = sys.argv[1:]
    {"empty": empty, "box": box, "place": place}[cmd](rest)
    print("ok")
