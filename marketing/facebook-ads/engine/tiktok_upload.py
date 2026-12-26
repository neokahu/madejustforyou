#!/usr/bin/env python3
"""Upload a test round to TikTok as an Upgraded Smart+ Sales campaign, everything DISABLED (TikTok's "paused").

Reads the same campaign file as upload_round.py (ads[]: label = ad key, adset_name, video_916, product_url, and a
"tiktok" block per ad with ad_text) plus a top-level "tiktok" block:
  {"advertiser_id", "pixel_id", "identity_id", "identity_type": "TT_USER" | "BC_AUTH_TT", "identity_bc_id" (for BC_AUTH_TT), "daily_budget_usd", "location_ids",
   "age": "OVER_TWENTY_FIVE", "optimization_event": "SHOPPING", "cta": "Shop now"}
Structure: 1 campaign (CBO, daily budget) -> one ad group per ad -> one Spark (Push) single-video ad named with its ad key.
Placement TikTok only; automatic creative add-ons and enhancements off so the video and text run as built.
Optimization is a purchase event only (owner rule: never add to cart).

  python3 tiktok_upload.py <campaign.json>              # dry run: checks files and settings, prints the plan
  python3 tiktok_upload.py <campaign.json> --execute    # build (resumes from reports/<test_id>-tiktok-ids.json)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

import upload_draft as U

API = "https://business-api.tiktok.com/open_api/v1.3/"
PURCHASE_EVENTS = {"SHOPPING"}   # TikTok's Complete Payment


class TikTok:
    def __init__(self, token: str, advertiser_id: str):
        self.t, self.a = token, advertiser_id

    def _do(self, req, path):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                out = json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            sys.exit(f"TikTok HTTP error on {path}: {e.read().decode()[:500]}")
        if out.get("code") != 0:
            sys.exit(f"TikTok error on {path}: {out.get('code')} {out.get('message')}")
        return out["data"]

    def get(self, path, q):
        q = {k: json.dumps(v) if isinstance(v, (list, dict)) else v for k, v in {"advertiser_id": self.a, **q}.items()}
        return self._do(urllib.request.Request(API + path + "?" + urllib.parse.urlencode(q), headers={"Access-Token": self.t}), path)

    def post(self, path, body):
        data = json.dumps({"advertiser_id": self.a, **body}).encode()
        return self._do(urllib.request.Request(API + path, data=data, method="POST",
                                               headers={"Access-Token": self.t, "Content-Type": "application/json"}), path)

    def upload_video(self, fp: Path, name: str) -> str:
        raw, boundary = fp.read_bytes(), uuid.uuid4().hex
        fields = {"advertiser_id": self.a, "upload_type": "UPLOAD_BY_FILE", "file_name": name,
                  "video_signature": hashlib.md5(raw).hexdigest()}
        body = b"".join(f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode() for k, v in fields.items())
        body += (f"--{boundary}\r\nContent-Disposition: form-data; name=\"video_file\"; filename=\"{fp.name}\"\r\n"
                 f"Content-Type: video/mp4\r\n\r\n").encode() + raw + f"\r\n--{boundary}--\r\n".encode()
        req = urllib.request.Request(API + "file/video/ad/upload/", data=body, method="POST",
                                     headers={"Access-Token": self.t, "Content-Type": f"multipart/form-data; boundary={boundary}"})
        d = self._do(req, "file/video/ad/upload/")
        return (d[0] if isinstance(d, list) else d)["video_id"]

    def cover_image(self, video_id: str, name: str) -> str:
        for _ in range(24):   # the cover URL appears once TikTok has processed the video
            info = self.get("file/video/ad/info/", {"video_ids": [video_id]})["list"][0]
            if info.get("video_cover_url"):
                return self.post("file/image/ad/upload/", {"upload_type": "UPLOAD_BY_URL", "image_url": info["video_cover_url"],
                                                          "file_name": name})["image_id"]
            time.sleep(5)
        sys.exit(f"video {video_id}: no cover after polling")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("content")
    ap.add_argument("--execute", action="store_true", help="write to TikTok (all DISABLED); default is a dry run")
    a = ap.parse_args()
    c = json.loads(Path(a.content).read_text())
    tt, tid, ads = c["tiktok"], c["test_id"], c["ads"]

    errs = []
    if tt.get("optimization_event") not in PURCHASE_EVENTS:
        errs.append(f"tiktok.optimization_event is {tt.get('optimization_event')!r}: every campaign optimizes for purchase")
    for ad in ads:
        if not (U.REPO / ad["video_916"]).exists():
            errs.append(f"{ad['label']}: missing {ad['video_916']}")
        txt = ad.get("tiktok", {}).get("ad_text", "")
        if not 1 <= len(txt) <= 100:
            errs.append(f"{ad['label']}: tiktok.ad_text must be 1-100 chars (is {len(txt)})")
    if errs:
        sys.exit("CHECK FAILED:\n  " + "\n  ".join(errs))
    print(f"{tid} TikTok: 1 Smart+ Sales campaign (DISABLED) · CBO ${tt['daily_budget_usd']}/day · {len(ads)} ad groups · "
          f"locations {tt['location_ids']} age {tt['age']} · {tt['optimization_event']} on pixel {tt['pixel_id']} · TikTok placement only")
    for ad in ads:
        print(f"  {ad['label']} | {ad['tiktok']['ad_text']} | {ad['product_url']} | {Path(ad['video_916']).name}")
    if not a.execute:
        print("dry run: nothing written. Add --execute.")
        return 0

    env = U.load_env(U.ENV_PATH)
    api = TikTok(env["TIKTOK_ACCESS_TOKEN"], tt["advertiser_id"])
    U.REPORTS.mkdir(exist_ok=True)
    state_p = U.REPORTS / f"{tid}-tiktok-ids.json"
    st = json.loads(state_p.read_text()) if state_p.exists() else {"test_id": tid, "ads": {}}
    save = lambda: state_p.write_text(json.dumps(st, indent=2))
    rid = lambda: str(time.time_ns() // 1000)

    if not st.get("cta_portfolio_id"):
        recs = api.get("creative/cta/recommend/", {"new_version": True, "objective_type": "WEB_CONVERSIONS", "promotion_type": "WEBSITE",
                                                   "placements": ["PLACEMENT_TIKTOK"], "region_codes": ["US"], "language": "en"})
        hit = next((r for r in recs["recommend_assets"] if r["asset_content"].strip().lower() == tt["cta"].lower()), None)
        if not hit:
            sys.exit(f"CTA {tt['cta']!r} not offered by TikTok")
        st["cta_portfolio_id"] = api.post("creative/portfolio/create/", {"creative_portfolio_type": "CTA",
            "portfolio_content": [{"asset_content": hit["asset_content"].strip(), "asset_ids": hit["asset_ids"]}]})["creative_portfolio_id"]
        save()
    if not st.get("campaign_id"):
        st["campaign_id"] = api.post("smart_plus/campaign/create/", {
            "request_id": rid(), "campaign_name": c["campaign"].get("name", tid), "objective_type": "WEB_CONVERSIONS",
            "sales_destination": "WEBSITE", "budget_optimize_on": True, "budget_mode": "BUDGET_MODE_DYNAMIC_DAILY_BUDGET",
            "budget": tt["daily_budget_usd"], "operation_status": "DISABLE"})["campaign_id"]
        save()
        print("campaign", st["campaign_id"])
    start = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    for ad in ads:
        key = ad["label"]
        rec = st["ads"].setdefault(key, {})
        if rec.get("ad_id"):
            continue
        if not rec.get("adgroup_id"):
            rec["adgroup_id"] = api.post("smart_plus/adgroup/create/", {
                "request_id": rid(), "campaign_id": st["campaign_id"], "adgroup_name": ad.get("adset_name") or key,
                "promotion_type": "WEBSITE", "optimization_goal": "CONVERT", "optimization_event": tt["optimization_event"],
                "pixel_id": tt["pixel_id"], "bid_type": "BID_TYPE_NO_BID", "billing_event": "OCPM",
                "placement_type": "PLACEMENT_TYPE_NORMAL", "placements": ["PLACEMENT_TIKTOK"],
                "targeting_optimization_mode": "AUTOMATIC",
                "targeting_spec": {"location_ids": tt["location_ids"], "spc_audience_age": tt["age"]},
                "schedule_type": "SCHEDULE_FROM_NOW", "schedule_start_time": start, "operation_status": "DISABLE"})["adgroup_id"]
            save()
        if not rec.get("video_id"):
            rec["video_id"] = api.upload_video(U.REPO / ad["video_916"], f"{key}_916")
            save()
        if not rec.get("image_id"):
            rec["image_id"] = api.cover_image(rec["video_id"], f"{key}_cover")
            save()
        rec["ad_id"] = api.post("smart_plus/ad/create/", {
            "adgroup_id": rec["adgroup_id"], "ad_name": key, "operation_status": "DISABLE",
            "creative_list": [{"creative_info": {"ad_format": "SINGLE_VIDEO", "identity_type": tt["identity_type"],
                                                 "identity_id": tt["identity_id"], "video_info": {"video_id": rec["video_id"]},
                                                 **({"identity_authorized_bc_id": tt["identity_bc_id"]} if tt.get("identity_bc_id") else {}),
                                                 "image_info": [{"web_uri": rec["image_id"]}]}}],
            "ad_text_list": [{"ad_text": ad["tiktok"]["ad_text"]}],
            "landing_page_url_list": [{"landing_page_url": ad["product_url"]}],
            "ad_configuration": {"call_to_action_id": st["cta_portfolio_id"], "creative_auto_add_toggle": False,
                                 "creative_auto_enhancement_strategy_list": []}})["smart_plus_ad_id"]
        save()
        print(f"  ✓ {key} adgroup={rec['adgroup_id']} ad={rec['ad_id']}")
    print(f"state -> {state_p}\nReview: https://ads.tiktok.com/i18n/perf/campaign?aadvid={tt['advertiser_id']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
