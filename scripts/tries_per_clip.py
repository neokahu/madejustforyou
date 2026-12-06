#!/usr/bin/env python3
"""Tries per clip from the media cost ledger (owner 2026-12-06: track the retake rate).

Every charged video generation is one try of a shot. Shot key = concept + the shot id after "CLIP-"
(K06-CLIP-S5d-cine, CLIP-S5d-fix and CLIP-S5d-t2 are three tries of K06 S5d). Reports tries per clip and
retake rate overall, per concept and per provider, with cost.

  python3 scripts/tries_per_clip.py [--product MJ4U-003] [--since 2026-12-01] [--images]
Keep new job names in the CLIP-<shot>-<variant> form so tries group correctly.
"""
import argparse, collections, csv, re
from pathlib import Path

LEDGER = Path(__file__).resolve().parents[1] / "marketing/facebook-ads/media-cost-ledger.csv"


def shot_key(r):
    m = re.search(r"(?:CLIP|FF|ST)-([A-Za-z0-9]+)", r["asset_name"])
    return (r["concept"] or "?", m.group(1) if m else r["asset_name"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--product", default="MJ4U-003")
    ap.add_argument("--slug", default="suncatcher-dog-memorial", help="product folder; matches rows whose product_id is blank (PlenxAI rows)")
    ap.add_argument("--since", default="")
    ap.add_argument("--images", action="store_true", help="frames instead of video clips")
    a = ap.parse_args()
    kind = "image" if a.images else "video"
    rows = [r for r in csv.DictReader(open(LEDGER))
            if r["media_type"] == kind and r["charge_status"] == "charged" and r["purpose"] not in ("tests", "model-test")
            and (not a.product or r["product_id"] == a.product or (not r["product_id"] and a.slug in r["output_file"])) and r["logged_at"][:10] >= a.since]
    shots = collections.defaultdict(list)
    for r in rows:
        shots[shot_key(r)].append(r)

    def line(label, keys):
        n_shot = len(keys)
        n_try = sum(len(shots[k]) for k in keys)
        cost = sum(float(r["price_usd"] or 0) for k in keys for r in shots[k])
        if n_shot:
            print(f"{label:14s} {n_shot:4d} shots {n_try:5d} tries  {n_try / n_shot:4.2f} tries/shot  "
                  f"retake {100 * (n_try - n_shot) / n_try:5.1f}%  ${cost:7.2f}  (${cost / n_shot:.2f}/finished shot)")

    print(f"{kind} generations, product {a.product or 'all'}, since {a.since or 'start'} (cost = ledger price_usd)")
    line("ALL", list(shots))
    for c in sorted({k[0] for k in shots}):
        line(f"  {c}", [k for k in shots if k[0] == c])
    for p in sorted({r["provider"] for r in rows}):
        line(f"  [{p}]", [k for k in shots if any(r["provider"] == p for r in shots[k])])


if __name__ == "__main__":
    main()
