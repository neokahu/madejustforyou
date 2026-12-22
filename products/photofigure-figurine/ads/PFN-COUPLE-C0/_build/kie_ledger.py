#!/usr/bin/env python3
"""Log one kie.ai job in the media cost ledger: kie_ledger.py <job.json> <out.png> <task_id> <credits> <usd> "<note>" [status]"""
import json, os, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), *[".."] * 5))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import media_ledger as ml  # noqa: E402

jf, out, tid, cr, usd, note = sys.argv[1:7]
st = sys.argv[7] if len(sys.argv) > 7 else "generated"
job = json.load(open(jf))
rows = ml.read()
row = {c: "" for c in ml.COLS}
row.update(ml.probe(os.path.join(ROOT, out)))
now = time.strftime("%Y-%m-%dT%H:%M:%S")
row.update({"logged_at": now, "created_at": now[:10], "product_id": "PFN-FIGURE", "test_id": "PFN-COUPLE-C0",
            "concept": "PFN-FIGURE-K01", "asset_name": os.path.splitext(os.path.basename(out))[0], "purpose": "frames",
            "media_type": "image", "provider": "kie", "model": job["model"], "prediction_id": tid,
            "charge_status": "charged", "price_usd": float(usd), "output_file": out, "status": st,
            "notes": f"{note} credits={cr}", "prompt": job["input"]["prompt"], "n_ref_images": len(job["input"].get("image_input") or job["input"].get("input_urls") or []),
            "request_params": json.dumps({k: v for k, v in job["input"].items() if k != "prompt"})})
rows.append(row)
ml.write(rows)
print("ledger +", row["asset_name"], usd)
