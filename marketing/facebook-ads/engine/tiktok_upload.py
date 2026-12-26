#!/usr/bin/env python3
"""Upload a test round to TikTok as an Upgraded Smart+ Sales campaign, everything DISABLED (TikTok's "paused").

Reads the same campaign file as upload_round.py (ads[]: label = ad key, adset_name, video_916, product_url, and a
"tiktok" block per ad with ad_text) plus a top-level "tiktok" block:
  {"advertiser_id", "pixel_id", "identity_id", "identity_type": "TT_USER" | "BC_AUTH_TT", "identity_bc_id" (for BC_AUTH_TT), "daily_budget_usd", "location_ids",
   "age": "OVER_TWENTY_FIVE", "optimization_event": "SHOPPING", "cta": "Shop now",
   "adgroup_budget_usd" (set: one daily budget per ad group, CBO off; unset: CBO on daily_budget_usd),
   "utm": {"utm_source": ..., ...} (appended to every landing URL, utm_content = the ad key)}
Per ad, "tiktok": {"ad_texts": [1-5 texts, <= 100 chars, <= 60 recommended], "videos": [9:16 files]} (videos default
to [video_916]).
Structure: 1 campaign -> one ad group per ad -> one Spark (Push) ad named with its ad key, holding every video of
that concept as a creative (TikTok wants several per ad group; see ~/Desktop/projects-restored/photofigure/ads/playbooks/TIKTOK-ADS-PLAYBOOK.md).
Placement TikTok only; automatic creative add-ons and enhancements off so the video and text run as built.
Optimization is a purchase event only (owner rule: never add to cart).

  python3 tiktok_upload.py <campaign.json>              # dry run: checks files and settings, prints the plan
  python3 tiktok_upload.py <campaign.json> --execute    # build (resumes from reports/<test_id>-tiktok-ids.json)
  ... --execute --start "2026-12-26 08:00:00" --enable   # ad groups start at that UTC time; everything created ON
A start time can only be set when an ad group is created (TikTok refuses to move it once it has passed), so set it here.
--enable is the launch: only when the owner has said to go live.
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
from urllib.parse import urlencode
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



def state_dir(content_path, content):
    """Where this campaign's saved ids live: <campaign file dir>/<"state_dir"> if the file names one (campaigns kept
    in another repo, e.g. the PhotoFigure hub), else marketing/facebook-ads/reports/. A wrong place means a rerun
    creates a second campaign, so the folder must already exist."""
    if content.get("state_dir"):
        d = (Path(content_path).resolve().parent / content["state_dir"])
        if not d.is_dir():
            sys.exit(f"state_dir {d} does not exist")
        return d
    return U.REPORTS

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("content")
    ap.add_argument("--execute", action="store_true", help="write to TikTok (all DISABLED); default is a dry run")
    ap.add_argument("--start", help="ad group start, UTC 'YYYY-MM-DD HH:MM:SS' (default: now)")
    ap.add_argument("--enable", action="store_true", help="create campaign, ad groups and ads ON (owner's go-live only)")
    a = ap.parse_args()
    c = json.loads(Path(a.content).read_text())
    tt, tid, ads = c["tiktok"], c["test_id"], c["ads"]

    errs = []
    if tt.get("optimization_event") not in PURCHASE_EVENTS:
        errs.append(f"tiktok.optimization_event is {tt.get('optimization_event')!r}: every campaign optimizes for purchase")
    for ad in ads:
        t = ad.setdefault("tiktok", {})
        t.setdefault("videos", [ad["video_916"]])
        t.setdefault("ad_texts", [t["ad_text"]] if t.get("ad_text") else [])
        for v in t["videos"]:
            if not (U.REPO / v).exists():
                errs.append(f"{ad['label']}: missing {v}")
        if not 1 <= len(t["ad_texts"]) <= 5:
            errs.append(f"{ad['label']}: 1-5 ad texts needed")
        for txt in t["ad_texts"]:
            if not 1 <= len(txt) <= 100:
                errs.append(f"{ad['label']}: ad text must be 1-100 chars (is {len(txt)}): {txt}")
            elif len(txt) > 60:
                print(f"  warn {ad['label']}: ad text over 60 chars ({len(txt)}): {txt}")
        ad["tt_url"] = ad["product_url"] + ("?" + urlencode({**tt["utm"], "utm_content": ad["label"]}) if tt.get("utm") else "")
    if errs:
        sys.exit("CHECK FAILED:\n  " + "\n  ".join(errs))
    budget = (f"${tt['adgroup_budget_usd']}/day per ad group (CBO off)" if tt.get("adgroup_budget_usd")
              else f"CBO ${tt['daily_budget_usd']}/day")
    print(f"{tid} TikTok: 1 Smart+ Sales campaign (DISABLED) on {tt['advertiser_id']} · {budget} · {len(ads)} ad groups · "
          f"locations {tt['location_ids']} age {tt['age']} · {tt['optimization_event']} on pixel {tt['pixel_id']} · TikTok placement only")
    for ad in ads:
        print(f"  {ad['label']} | {ad['tt_url']}")
        for v in ad["tiktok"]["videos"]:
            print(f"      video {Path(v).name}")
        for txt in ad["tiktok"]["ad_texts"]:
            print(f"      text  ({len(txt)}) {txt}")
    if not a.execute:
        print("dry run: nothing written. Add --execute.")
        return 0

    env = U.load_env(U.ENV_PATH)
    api = TikTok(env["TIKTOK_ACCESS_TOKEN"], tt["advertiser_id"])
    U.REPORTS.mkdir(exist_ok=True)
    state_p = state_dir(a.content, c) / f"{tid}-tiktok-ids.json"
    st = json.loads(state_p.read_text()) if state_p.exists() else {"test_id": tid, "ads": {}}
    save = lambda: state_p.write_text(json.dumps(st, indent=2))
    rid = lambda: str(time.time_ns() // 1000)
    status = "ENABLE" if a.enable else "DISABLE"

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
            "sales_destination": "WEBSITE", "operation_status": "DISABLE",
            **({"budget_optimize_on": False, "budget_mode": "BUDGET_MODE_INFINITE"} if tt.get("adgroup_budget_usd") else
               {"budget_optimize_on": True, "budget_mode": "BUDGET_MODE_DYNAMIC_DAILY_BUDGET", "budget": tt["daily_budget_usd"]})})["campaign_id"]
        save()
        print("campaign", st["campaign_id"])
    start = a.start or datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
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
                "schedule_type": "SCHEDULE_FROM_NOW", "schedule_start_time": start, "operation_status": status,
                **({"budget_mode": "BUDGET_MODE_DYNAMIC_DAILY_BUDGET", "budget": tt["adgroup_budget_usd"]}
                   if tt.get("adgroup_budget_usd") else {})})["adgroup_id"]
            save()
        vids = rec.setdefault("videos", {})
        for v in ad["tiktok"]["videos"]:
            name = Path(v).stem
            m = vids.setdefault(name, {})
            if not m.get("video_id"):
                m["video_id"] = api.upload_video(U.REPO / v, f"{key}_{name}"[:100])
                save()
            if not m.get("image_id"):
                m["image_id"] = api.cover_image(m["video_id"], f"{key}_{name}_cover"[:100])
                save()
        idn = {"identity_type": tt["identity_type"], "identity_id": tt["identity_id"],
               **({"identity_authorized_bc_id": tt["identity_bc_id"]} if tt.get("identity_bc_id") else {})}
        cfg = {"call_to_action_id": st["cta_portfolio_id"], "creative_auto_add_toggle": False,
               "creative_auto_enhancement_strategy_list": []}
        q = urllib.parse.parse_qsl(urllib.parse.urlparse(ad["tt_url"]).query)   # utm_params must match the URL's
        if q:
            cfg["utm_params"] = [{"key": k, "value": v} for k, v in q]
        rec["ad_id"] = api.post("smart_plus/ad/create/", {
            "adgroup_id": rec["adgroup_id"], "ad_name": key, "operation_status": status,
            "creative_list": [{"creative_info": {"ad_format": "SINGLE_VIDEO", **idn, "video_info": {"video_id": m["video_id"]},
                                                 "image_info": [{"web_uri": m["image_id"]}]}} for m in vids.values()],
            "ad_text_list": [{"ad_text": t} for t in ad["tiktok"]["ad_texts"]],
            "landing_page_url_list": [{"landing_page_url": ad["tt_url"]}],
            "ad_configuration": cfg})["smart_plus_ad_id"]
        save()
        print(f"  ✓ {key} adgroup={rec['adgroup_id']} ad={rec['ad_id']} {status} start {start} UTC")
    if a.enable:
        api.post("smart_plus/campaign/status/update/", {"campaign_ids": [st["campaign_id"]], "operation_status": "ENABLE"})
        print("campaign", st["campaign_id"], "ENABLED")
    print(f"state -> {state_p}\nReview: https://ads.tiktok.com/i18n/perf/campaign?aadvid={tt['advertiser_id']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
