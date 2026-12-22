#!/usr/local/bin/python3
"""Append one BOTSD clip job to the media cost ledger from botsd.py's last JSON line.
  botsd_log.py <job.json> <run.log> <label> <notes>   (run from the repo root)"""
import json, os, sys, time, fcntl
sys.path.insert(0, "scripts"); import media_ledger as ml
jf, logf, label, notes = sys.argv[1:5]
last = [l for l in open(logf).read().splitlines() if l.strip().startswith("{")][-1]
res = json.loads(last); job = json.load(open(jf))
out = res.get("out") or ""
rel = os.path.relpath(os.path.abspath(out), os.getcwd()) if out else ""
lk = open(".cache/ledger.lock", "w"); fcntl.flock(lk, fcntl.LOCK_EX)
rows = ml.read(); row = {c: "" for c in ml.COLS}
if rel and os.path.exists(rel):
    row.update(ml.probe(rel))
now = time.strftime("%Y-%m-%dT%H:%M:%S")
ok = res.get("status") == "completed"
row.update({"logged_at": now, "created_at": now[:10], "product_id": "MJ4U-ROSE", "test_id": "MJ4U-ROSE-C0",
            "concept": "K02", "asset_name": label, "purpose": "clip", "media_type": "video", "provider": "botsd",
            "model": job["model"], "prediction_id": res.get("job_id", ""),
            "charge_status": "charged" if ok else "refunded?", "price_usd": res.get("usd", 0) if ok else 0,
            "elapsed_s": res.get("elapsed_s", ""), "output_file": rel, "status": "generated",
            "notes": f"{notes} points={res.get('points')} status={res.get('status')}",
            "n_ref_images": len(job.get("images", [])), "prompt": job["prompt"],
            "request_params": json.dumps({k: v for k, v in job.items() if k != "prompt"})})
rows.append(row); ml.write(rows); fcntl.flock(lk, fcntl.LOCK_UN)
print("logged", label, row["price_usd"], res.get("status"))
