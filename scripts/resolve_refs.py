#!/usr/bin/env python3
"""Resolve "@file:<repo-relative path>" references in a kie prompt JSON to uploaded URLs.

  python3 scripts/resolve_refs.py <prompt.json> <out.json>

Any string value (top level or inside a list) of the form "@file:products/.../x.png" is uploaded once with
scripts/kie_upload.sh (free; kie keeps uploads 24 h) and replaced by its URL. Uploads are cached in
.cache/kie-uploads.json by path + mtime + size, and entries older than 20 h are refreshed. Prompt files can name
references that don't exist yet (views made earlier in the same run); they resolve when the run reaches them.
"""
import json, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "kie-uploads.json")
MAX_AGE = 20 * 3600


def load_cache():
    try:
        return json.load(open(CACHE))
    except Exception:
        return {}


def upload(path, cache):
    full = os.path.join(ROOT, path)
    if not os.path.isfile(full):
        sys.exit(f"missing reference: {path}")
    st = os.stat(full)
    key = f"{path}|{int(st.st_mtime)}|{st.st_size}"
    hit = cache.get(key)
    if hit and time.time() - hit["t"] < MAX_AGE:
        return hit["url"]
    out = subprocess.run(["bash", os.path.join(ROOT, "scripts/kie_upload.sh"), full],
                         capture_output=True, text=True, check=True).stdout.strip()
    url = out.split("\t")[-1]
    cache[key] = {"url": url, "t": time.time()}
    return url


def resolve(v, cache):
    if isinstance(v, str) and v.startswith("@file:"):
        return upload(v[6:], cache)
    if isinstance(v, list):
        return [resolve(x, cache) for x in v]
    return v


def main(src, dst):
    d = json.load(open(src))
    cache = load_cache()
    d = {k: resolve(v, cache) for k, v in d.items()}
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    json.dump(cache, open(CACHE, "w"))
    json.dump(d, open(dst, "w"))
    print(dst)


if __name__ == "__main__":
    main(*sys.argv[1:3])
