#!/usr/bin/env python3
"""Ledger helper for PFN-COUPLE-C0 (images + clips) (media_ledger.infer only knows MJ4U-NNN paths).

  pfn_ledger.py fix                                   # fill product/test/concept on plenx rows under this folder
  pfn_ledger.py botsd <job.json> <clip.mp4> <notes>   # append one BOTSD clip row (reads the job's journal line)
  pfn_ledger.py status <asset_name> keeper|rejected [reason]
"""
import json, os, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), *[".."] * 5))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import media_ledger as ml  # noqa: E402

PREFIX = "products/photofigure-figurine/ads/PFN-COUPLE-C0/"
IDS = {"product_id": "PFN-FIGURE", "test_id": "PFN-COUPLE-C0", "concept": "PFN-FIGURE-K01"}
USD_PER_P = 0.0175


def fix(rows):
    for r in rows:
        if r.get("output_file", "").startswith(PREFIX):
            r.update(IDS)
    return rows


def botsd(job_path, clip, notes, purpose="clips"):
    job = json.load(open(job_path))
    rel = os.path.relpath(os.path.abspath(clip), ROOT)
    jl = [json.loads(l) for l in open(os.path.expanduser("~/.cache/botsd/jobs.jsonl")) if l.strip()]
    mine = [j for j in jl if os.path.abspath(str(j.get("out", ""))) == os.path.abspath(clip)
            or str(j.get("out", "")).endswith(os.path.basename(clip))]
    jid = (mine[-1].get("job_id") or mine[-1].get("id")) if mine else ""
    pts = mine[-1].get("cost", 12) if mine else 12
    rows = ml.read()
    row = {c: "" for c in ml.COLS}
    row.update(ml.probe(clip))
    now = time.strftime("%Y-%m-%dT%H:%M:%S")
    row.update(IDS)
    row.update({"logged_at": now, "created_at": now[:10], "asset_name": os.path.splitext(os.path.basename(clip))[0],
                "purpose": purpose, "media_type": "image" if job.get("kind") == "image" else "video", "provider": "botsd", "model": job["model"], "prediction_id": jid,
                "charge_status": "charged", "price_usd": round(pts * USD_PER_P, 4), "output_file": rel,
                "status": "generated", "notes": f"{notes} points={pts}", "prompt": job["prompt"],
                "n_ref_images": len(job.get("images", [])),
                "request_params": json.dumps({k: v for k, v in job.items() if k != "prompt"})})
    rows.append(row)
    ml.write(rows)
    print("ledger +", row["asset_name"], row["price_usd"], jid)


def status(name, st, reason):
    rows = ml.read()
    for r in rows:
        if r["asset_name"] == name and r.get("test_id") == "PFN-COUPLE-C0":
            r["status"] = st
            if reason:
                r["notes"] = (r["notes"] + f" | {st.upper()}: {reason}").strip()
    ml.write(rows)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "fix":
        ml.write(fix(ml.read()))
    elif a[0] == "botsd":
        botsd(a[1], a[2], a[3] if len(a) > 3 else "", a[4] if len(a) > 4 else "clips")
    elif a[0] == "status":
        status(a[1], a[2], a[3] if len(a) > 3 else "")
