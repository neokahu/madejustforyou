#!/usr/bin/env python3
"""Turn a PlenxAI NBP job file into a kie.ai nano-banana-pro input file (owner 2026-12-22: "use kie.ai for images").
Runs NO model. Uploads refs with scripts/kie_upload.sh (free, 24 h) and writes <job>-kie.json:
  {prompt, image_input: [urls], aspect_ratio, resolution: "2K", output_format: "png",
   shot, method, images: ["@file:..."]}   # shot/method/images are for the pipeline guard
  python3 _build/to_kie.py <plenx job.json> ...
"""
import json, os, subprocess, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), *[".."] * 5))
for jf in sys.argv[1:]:
    j = json.load(open(jf))
    files = [r.replace("@file:", "") for r in j.get("reference_images", [])]
    out = subprocess.run(["bash", "scripts/kie_upload.sh", *files], cwd=REPO, capture_output=True, text=True, check=True).stdout
    urls = dict(l.split("\t", 1) for l in out.strip().splitlines())
    k = {"prompt": j["prompt"], "image_input": [urls[f].strip() for f in files], "aspect_ratio": "9:16",
         "resolution": "2K", "output_format": "png", "shot": j["shot"], "kind": "image", "model": "nano-banana-pro", "images": j["reference_images"]}
    if j.get("method"):
        k["method"] = j["method"]
    dst = jf.replace(".json", "-kie.json")
    json.dump(k, open(dst, "w"), indent=1, ensure_ascii=False)
    print(dst, len(k["image_input"]), "refs")
