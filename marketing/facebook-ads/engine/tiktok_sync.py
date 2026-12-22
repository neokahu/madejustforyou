#!/usr/bin/env python3
"""Sync TikTok ad results into the ads database (Supabase mj4u-ads), next to Meta's (db_sync.py).

  python3 tiktok_sync.py pull --days 7   # ad-level daily report -> ad_metrics_daily (platform='tiktok'); read-only on TikTok
  python3 tiktok_sync.py media           # each registered ad's status, video cover and preview -> platform_ads
  python3 tiktok_sync.py all  --days 7   # media + pull
  python3 tiktok_sync.py rebuild         # re-derive typed columns from stored raw rows (after changing typed_from_raw)
  python3 tiktok_sync.py token --auth-code CODE   # one-time: trade an advertiser authorization code for a long-term token

Needs in ../.env: TIKTOK_ACCESS_TOKEN, TIKTOK_ADVERTISER_IDS (comma-separated: every ad account to read),
SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY. `token` needs TIKTOK_APP_ID and TIKTOK_APP_SECRET instead of the token.
Without TIKTOK_ACCESS_TOKEN the sync says so and exits 0, so the daily job keeps running Meta.

Same rules as the Meta sync: only ads whose name holds a registered ad_key are stored; the full TikTok row is kept in
`raw` and `typed_from_raw()` is the ONE place counting rules live. TikTok's API is the same one the TikTok for Business
MCP connector wraps (open_api v1.3), so a row seen through the connector has this exact shape. Stdlib only.
"""
from __future__ import annotations
import argparse, ast, datetime as dt, json, re, sys, urllib.error, urllib.parse, urllib.request
from db_sync import DB, ad_key_of, heartbeat
from upload_draft import load_env, ENV_PATH

API = "https://business-api.tiktok.com/open_api/v1.3/"
PLATFORM = "tiktok"
# Every ad-level metric we use or may want later (all checked valid on 2026-12-22). Names TikTok rejects are dropped and
# logged, so a renamed metric never stops the job. The full row TikTok returns is stored in ad_metrics_daily.raw.
METRICS_ALL = (
    "ad_name,campaign_id,campaign_name,adgroup_id,adgroup_name,currency,spend,impressions,reach,frequency,clicks,ctr,cpc,cpm,"
    "video_play_actions,video_watched_2s,video_watched_6s,video_views_p25,video_views_p50,video_views_p75,video_views_p100,"
    "average_video_play,average_video_play_per_user,engaged_view,likes,comments,shares,follows,profile_visits,"
    "total_landing_page_view,web_event_add_to_cart,initiate_checkout,checkout,complete_payment,total_complete_payment_rate,"
    "complete_payment_roas,purchase,total_purchase_value,conversion,result")
INVALID_METRICS_RE = re.compile(r"Invalid metric fields:\s*(\[[^\]]*\])")


class TikTokError(Exception):
    def __init__(self, code, message):
        super().__init__(f"TikTok API {code}: {message}")
        self.code, self.message = code, message


def call(token: str, path: str, params: dict) -> dict:
    """GET one TikTok API endpoint; lists and dicts are sent JSON-encoded, as the API expects. Returns `data`."""
    q = {k: (json.dumps(v) if isinstance(v, (list, dict)) else v) for k, v in params.items()}
    req = urllib.request.Request(API + path + "?" + urllib.parse.urlencode(q), headers={"Access-Token": token})
    try:
        body = json.loads(urllib.request.urlopen(req, timeout=120).read())
    except urllib.error.HTTPError as e:
        raise TikTokError(e.code, e.read().decode(errors="replace")[:500])
    if body.get("code") != 0:
        raise TikTokError(body.get("code"), body.get("message"))
    return body.get("data") or {}


def pages(token: str, path: str, params: dict, size: int):
    """Yield every item of a paginated list endpoint."""
    page = 1
    while True:
        data = call(token, path, {**params, "page": page, "page_size": size})
        yield from data.get("list", [])
        if page >= (data.get("page_info") or {}).get("total_page", 0):
            return
        page += 1


def invalid_metrics(message: str) -> list[str]:
    """The metric names a 40002 error rejects, e.g. "Invalid metric fields: ['x', 'y']" -> ['x', 'y']."""
    m = INVALID_METRICS_RE.search(message or "")
    return list(ast.literal_eval(m.group(1))) if m else []


def n(v, kind=float):
    """TikTok sends every metric as a string; '-' or '' means not applicable."""
    try:
        return kind(float(v))
    except (TypeError, ValueError):
        return None


def typed_from_raw(row: dict) -> dict:
    """The ONE transform from a raw TikTok report row ({dimensions:{ad_id, stat_time_day}, metrics:{...}}) to the typed
    columns Hook Lab reads. Change counting rules here, then run `tiktok_sync.py rebuild`.
    Hook = 2-second views, hold = 6-second views (TikTok's own short-view and focused-view marks; Meta uses 3 s and
    ThruPlay, so the two platforms' rates are never compared). Purchase metrics come from the TikTok pixel's
    Complete Payment event; check them against Shopify on the first real orders."""
    d, m = row["dimensions"], row["metrics"]
    v2, v6 = n(m.get("video_watched_2s"), int), n(m.get("video_watched_6s"), int)
    return {
        "platform": PLATFORM, "platform_ad_id": str(d["ad_id"]), "date": d["stat_time_day"][:10],
        "ad_name": m.get("ad_name"), "adset_id": m.get("adgroup_id"), "campaign_id": m.get("campaign_id"),
        "currency": m.get("currency"),
        "impressions": n(m.get("impressions"), int) or 0, "reach": n(m.get("reach"), int) or 0,
        "spend": n(m.get("spend")) or 0.0, "link_clicks": n(m.get("clicks"), int) or 0,
        "video_plays": n(m.get("video_play_actions"), int) or 0,
        "video_2s": v2, "video_6s": v6, "hook_views": v2, "hold_views": v6,
        "video_3s": None, "thruplays": None, "video_p95": None,
        **{f"video_p{p}": n(m.get(f"video_views_p{p}"), int) or 0 for p in (25, 50, 75, 100)},
        "avg_watch_s": n(m.get("average_video_play")),
        "add_to_cart": n(m.get("web_event_add_to_cart"), int) or 0,
        "checkouts": n(m.get("initiate_checkout"), int) or 0,
        "purchases": n(m.get("complete_payment"), int) or 0,
        "purchase_value": n(m.get("total_complete_payment_rate")) or 0.0}


def settings(env: dict) -> tuple[str, list[str]] | None:
    token, ids = env.get("TIKTOK_ACCESS_TOKEN"), [i.strip() for i in env.get("TIKTOK_ADVERTISER_IDS", "").split(",") if i.strip()]
    if not token:
        return None
    if not ids:
        sys.exit(f"TIKTOK_ACCESS_TOKEN is set but TIKTOK_ADVERTISER_IDS is empty in {ENV_PATH}")
    return token, ids


def registered(db: DB) -> tuple[set, dict]:
    keys = {a["ad_key"] for a in db.select("ads", "select=ad_key")}
    by_id = {a["platform_ad_id"]: a["ad_key"] for a in db.select("platform_ads", f"select=platform_ad_id,ad_key&platform=eq.{PLATFORM}")}
    return keys, by_id


def key_for(ad_id: str, name: str | None, keys: set, by_id: dict) -> str | None:
    k = ad_key_of(name)
    return by_id.get(str(ad_id)) or (k if k in keys else None)


def report(token: str, advertiser_id: str, since: str, until: str) -> tuple[list[dict], list[str], str]:
    """Every ad's daily rows in [since, until] (max 30 days per call, TikTok's limit for daily rows)."""
    metrics, dropped = METRICS_ALL.split(","), []
    params = {"advertiser_id": advertiser_id, "report_type": "BASIC", "data_level": "AUCTION_AD",
              "dimensions": ["ad_id", "stat_time_day"], "start_date": since, "end_date": until,
              "filtering": [{"field_name": "ad_status", "filter_type": "IN", "filter_value": '["STATUS_ALL"]'}]}
    while True:
        try:
            rows = list(pages(token, "report/integrated/get/", {**params, "metrics": metrics}, 1000))
            return rows, dropped, ",".join(metrics)
        except TikTokError as e:
            bad = [x for x in invalid_metrics(e.message) if x in metrics]
            if e.code != 40002 or not bad:
                raise
            metrics = [x for x in metrics if x not in bad]; dropped += bad


def pull(db: DB, token: str, ids: list[str], days: int):
    until = dt.date.today()
    since = until - dt.timedelta(days=min(days, 29))
    keys, by_id = registered(db)
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    out, skipped = [], set()
    for adv in ids:
        rows, dropped, used = report(token, adv, since.isoformat(), until.isoformat())
        for r in rows:
            key = key_for(r["dimensions"]["ad_id"], r["metrics"].get("ad_name"), keys, by_id)
            if not key:                              # not built under the framework (not registered): don't store
                skipped.add(r["metrics"].get("ad_name")); continue
            out.append({**typed_from_raw(r), "ad_key": key, "raw": r, "fields_requested": used, "pulled_at": now})
        print(f"  advertiser {adv}: {len(rows)} ad-days from TikTok (dropped by API: {', '.join(dropped) or 'none'})")
    if out:
        db.upsert("ad_metrics_daily", out, "platform,platform_ad_id,date")
    db.ad_days = len(out)
    print(f"  {len(out)} TikTok ad-days stored {since}..{until}")
    if skipped:
        print(f"  skipped {len(skipped)} unregistered ads (not in the creative log): " + "; ".join(sorted(map(str, skipped))[:10]))


def media(db: DB, token: str, ids: list[str]):
    keys, by_id = registered(db)
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    out = []
    for adv in ids:
        ads = [a for a in pages(token, "ad/get/", {"advertiser_id": adv}, 1000)
               if key_for(a["ad_id"], a.get("ad_name"), keys, by_id)]
        vids = sorted({a["video_id"] for a in ads if a.get("video_id")})
        info = {}
        for i in range(0, len(vids), 60):
            for v in call(token, "file/video/ad/info/", {"advertiser_id": adv, "video_ids": vids[i:i + 60]}).get("list", []):
                info[v["video_id"]] = v
        for a in ads:
            v = info.get(a.get("video_id")) or {}
            out.append({"platform": PLATFORM, "platform_ad_id": str(a["ad_id"]), "ad_key": key_for(a["ad_id"], a.get("ad_name"), keys, by_id),
                        "account_id": adv, "ad_name": a.get("ad_name"), "campaign_id": a.get("campaign_id"),
                        "adgroup_id": a.get("adgroup_id"), "status": a.get("secondary_status") or a.get("operation_status"),
                        "video_id": a.get("video_id"), "thumbnail_url": v.get("video_cover_url"),
                        "preview_url": v.get("preview_url"), "video_length_s": n(v.get("duration")),
                        "raw": {"ad": a, "video": v or None}, "refreshed_at": now})
    if out:
        db.upsert("platform_ads", out, "platform,platform_ad_id")
    print(f"  TikTok ads media: {len(out)} registered ads updated")


def rebuild(db: DB):
    """Re-derive every typed TikTok column from the stored raw rows. No TikTok calls."""
    rows, off = [], 0
    while True:
        page = db.select("ad_metrics_daily", f"select=ad_key,raw&platform=eq.{PLATFORM}&raw=not.is.null&order=platform_ad_id,date&limit=1000&offset={off}")
        rows += page; off += len(page)
        if len(page) < 1000:
            break
    out = [{**typed_from_raw(r["raw"]), "ad_key": r["ad_key"]} for r in rows]
    if out:
        db.upsert("ad_metrics_daily", out, "platform,platform_ad_id,date")
    print(f"  rebuild: {len(out)} TikTok ad-days re-derived from stored raw rows")


def token(env: dict, auth_code: str):
    """Trade the auth_code TikTok adds to the app's redirect URL for a long-term access token (does not expire)."""
    body = json.dumps({"app_id": env["TIKTOK_APP_ID"], "secret": env["TIKTOK_APP_SECRET"], "auth_code": auth_code}).encode()
    req = urllib.request.Request(API + "oauth2/access_token/", data=body, method="POST", headers={"Content-Type": "application/json"})
    res = json.loads(urllib.request.urlopen(req, timeout=60).read())
    if res.get("code") != 0:
        sys.exit(f"TikTok token exchange: {res.get('code')} {res.get('message')}")
    d = res["data"]
    print(f"Token received for advertisers {', '.join(map(str, d.get('advertiser_ids', [])))}.\n"
          f"Add to {ENV_PATH}:\nTIKTOK_ACCESS_TOKEN={d['access_token']}\nTIKTOK_ADVERTISER_IDS={','.join(map(str, d.get('advertiser_ids', [])))}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["pull", "media", "all", "rebuild", "token"])
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--auth-code")
    a = ap.parse_args()
    env = load_env(ENV_PATH)
    if a.cmd == "token":
        return token(env, a.auth_code or sys.exit("token needs --auth-code"))
    db = DB(env["SUPABASE_URL"], env["SUPABASE_SERVICE_ROLE_KEY"])
    if a.cmd == "rebuild":
        return rebuild(db)
    cfg = settings(env)
    if not cfg:
        print(f"  TikTok: no TIKTOK_ACCESS_TOKEN in {ENV_PATH}, skipped (see db/README.md, TikTok)")
        return
    started, cmd = dt.datetime.now(dt.timezone.utc).isoformat(), f"tiktok {a.cmd}"
    try:
        if a.cmd in ("media", "all"):
            media(db, *cfg)
        if a.cmd in ("pull", "all"):
            pull(db, *cfg, a.days)
    except BaseException as e:                       # record the failure, then fail loudly
        if not isinstance(e, SystemExit) or e.code not in (0, None):
            heartbeat(db, cmd, started, False, getattr(db, "ad_days", None), str(e)[:500])
        raise
    heartbeat(db, cmd, started, True, getattr(db, "ad_days", None), "ok")


if __name__ == "__main__":
    main()
