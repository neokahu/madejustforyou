#!/usr/bin/env python3
"""Upload a deep-plan test round (C0/H1/C1/C2/H2) as a PAUSED draft, the way the plan deck sets it up:
one campaign -> ONE ad set per ad (same audience and placements) -> one ad named with its ad key. Budget is ABO
(adset.daily_budget_usd, equal per ad set) by default, or CBO when campaign.daily_budget_usd is set (the campaign
holds the budget and the bid strategy; ad sets get none). Each ad carries both ratios through placement asset customization
(9:16 -> Stories/Reels, 4:5 -> Feed; CRITERIA E11) and opts out of every Advantage+ creative enhancement
(config/creative_features_optout.json = the keys Meta accepted on our live creatives), audio included.

Reads the same ad-content.json as upload_draft.py (copy format enforced by its validate_and_render), plus per ad:
  label = ad key, video_916, video_45, optional product_url (else the top-level one)
  and top-level: test_id, instagram_user_id, placement_map, adset.placements.
Optional ad.primary_texts (owner 2026-12-30, #02/#06): 2-5 primary texts as text options in ONE ad (list of line arrays,
each checked like primary_text; they go out as asset_feed_spec bodies, with Advantage+ creative on or off). Without it
the single primary_text is sent as before.
Optional per-ad overrides (one campaign mixing a control with auto-on cells): ad.auto_enhancements (true/false, else the
top-level value) and ad.advantage_audience (true/false, else adset.advantage_audience). No adset.placements = Advantage+
(automatic) placements; the 9:16 / 4:5 asset customization rules still apply to whatever placements Meta picks.

  python3 upload_round.py <ad-content.json>                  # dry run: lint, check files and keys, print the plan
  python3 upload_round.py <ad-content.json> --execute --limit 1   # build the first ad only (check it in Ads Manager)
  python3 upload_round.py <ad-content.json> --execute         # build the rest (resumes; never duplicates)
Everything is created PAUSED. State (ids per ad) is kept in reports/<test_id>-draft-ids.json, so a rerun resumes.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import upload_draft as U
from db_sync import ad_key_of

HERE = Path(__file__).resolve().parent
OPTOUT = json.loads((HERE / "config/creative_features_optout.json").read_text())
# Video features that broke text-option video creatives (several texts, one video): with them opted in, T4 and T3 Grandpa
# went WITH_ISSUES, "Ad Processing Error" 2643026, and Meta never built the post; T3 Dog, same setup without them, ran
# (2026-12-30). Left out of every such creative, on or off.
TEXT_OPTION_VIDEO_UNSUPPORTED = ["creative_stickers", "ig_video_native_subtitle", "replace_media_text", "text_translation",
                                 "translate_voiceover", "video_uncrop"]


def check(content, ads):
    errs = []
    for ad in ads:
        if ad_key_of(ad["label"]) != ad["label"]:
            errs.append(f"{ad['label']}: label is not an ad key (README §4a)")
        for r in ("916", "45"):
            p = U.REPO / ad[f"video_{r}"]
            if not p.exists():
                errs.append(f"{ad['label']}: missing {p}")
    if content["adset"].get("custom_event_type") != "PURCHASE":   # owner 2026-12-05: purchase only, never add to cart
        errs.append(f"adset.custom_event_type is {content['adset'].get('custom_event_type')!r}: every campaign optimizes for PURCHASE")
    for k in ("test_id", "instagram_user_id", "placement_map"):
        if k not in content:
            errs.append(f"missing top-level {k}")
    if errs:
        sys.exit("CHECK FAILED:\n  " + "\n  ".join(errs))


def auto_on(content, ad):
    """Advantage+ creative enhancements for this ad: the ad's own "auto_enhancements" if set, else the campaign-wide one
    (default off, house rule)."""
    return bool(ad.get("auto_enhancements", content.get("auto_enhancements", False)))


def targeting_for(aset, ad):
    """Ad set targeting for one ad: no adset.placements = Advantage+ (automatic) placements; Advantage+ audience from
    the ad's own "advantage_audience" if set, else adset.advantage_audience."""
    pl = aset.get("placements") or {}
    return {"geo_locations": {"countries": aset["countries"]}, "age_min": aset["age_min"], "age_max": aset["age_max"],
            **({"publisher_platforms": [p for p in ("facebook", "instagram") if pl.get(f"{p}_positions")], **pl} if pl else {}),
            "targeting_automation": {"advantage_audience": 1 if ad.get("advantage_audience", aset.get("advantage_audience")) else 0}}


MAX_TEXTS = 5  # Meta's limit on asset_feed_spec bodies


def render(content):
    """validate_and_render, plus ad.primary_texts: every text passes the same copy check, and the ad carries all of
    them as "messages" (its "message" stays the first, so old single-text files behave exactly as before)."""
    for ad in content["ads"]:
        pts = ad.get("primary_texts")
        if pts is None:
            continue
        if not isinstance(pts, list) or not 2 <= len(pts) <= MAX_TEXTS:
            sys.exit(f"FORMAT ERROR [{ad.get('label', '?')}]: primary_texts needs 2-{MAX_TEXTS} texts (each an array of lines)")
        ad["primary_text"] = pts[0]
    ads, warns = U.validate_and_render(content)
    for ad in ads:
        if ad.get("primary_texts"):
            msgs = []
            for pt in ad["primary_texts"]:
                r, w = U.validate_and_render({**content, "ads": [{**ad, "primary_text": pt}]})
                msgs.append(r[0]["message"])
                warns += [x for x in w if x not in warns]
            ad["messages"] = msgs
    return ads, warns


def bodies(ad):
    return ad.get("messages") or [ad["message"]]


def creative_spec(content, ad, vids, thumbs):
    pm = content["placement_map"]
    # Meta allows ONE body per placement rule (error 1885878, 2026-12-30), so an ad with several texts goes out with
    # the 9:16 video on every placement and no rules (owner 2026-12-30, option 1: "4 texts in one ad, one video").
    one_video = len(bodies(ad)) > 1
    rules = []
    for i, r in enumerate(() if one_video else ("916", "45")):
        spec = {"publisher_platforms": [p for p in ("facebook", "instagram") if pm[r].get(f"{p}_positions")]}
        spec.update({k: v for k, v in pm[r].items() if v})
        rules.append({"customization_spec": spec, "video_label": {"name": f"r{r}"}, "priority": i + 1})
    ratios = ("916",) if one_video else ("916", "45")
    afs = {"videos": [{"video_id": vids[r], "thumbnail_url": thumbs[r], "adlabels": [{"name": f"r{r}"}]} for r in ratios],
           "bodies": [{"text": m} for m in bodies(ad)], "titles": [{"text": t} for t in ad.get("headlines") or [ad["headline"]]],
           "descriptions": [{"text": d} for d in ad.get("descriptions") or [ad.get("description", content["description"])]],
           "link_urls": [{"website_url": ad.get("product_url", content["product_url"])}], "call_to_action_types": [content["cta"]],
           "ad_formats": ["SINGLE_VIDEO"], "audios": []}
    if rules:
        afs.update({"optimization_type": "PLACEMENT", "asset_customization_rules": rules})
    oss = {"page_id": content["page_id"], "instagram_user_id": content["instagram_user_id"]}
    if not rules:   # text options in a normal ad set: video, link and button in the story, only the texts in the feed
        link = ad.get("product_url", content["product_url"])   # (a feed with videos = Dynamic Creative: error 1885998)
        oss["video_data"] = {"video_id": vids["916"], "image_url": thumbs["916"],
                             "call_to_action": {"type": content["cta"], "value": {"link": link}}}
        afs = {k: afs[k] for k in ("bodies", "titles", "descriptions")}
        afs["optimization_type"] = "DEGREES_OF_FREEDOM"
    # all enhancements off by default (house rule); "auto_enhancements": true turns them all on (owner-approved tests only)
    enroll = "OPT_IN" if auto_on(content, ad) else "OPT_OUT"
    skip = set(content.get("enhancements_unsupported", [])) | (set(TEXT_OPTION_VIDEO_UNSUPPORTED) if one_video else set())
    dof = {"creative_features_spec": {k: {"enroll_status": enroll} for k in OPTOUT if k not in skip}}
    return {"name": ad["label"], "object_story_spec": json.dumps(oss), "asset_feed_spec": json.dumps(afs),
            "degrees_of_freedom_spec": json.dumps(dof)}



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
    ap.add_argument("--execute", action="store_true", help="write to Meta (PAUSED); default is a dry run")
    ap.add_argument("--limit", type=int, default=None, help="build at most N new ads this run")
    ap.add_argument("--update-copy", action="store_true",
                    help="give built ads a new creative (same videos, current copy and link) and switch each ad to it; ad ids stay")
    ap.add_argument("--replace", metavar="AD_KEY", action="append", default=[],
                    help="build a NEW ad (next version, e.g. _v01 -> _v02) with a new creative from the current copy in the same "
                         "ad set, for an ad whose creative Meta cannot process; the old ad stays paused. Repeatable.")
    ap.add_argument("--activate", action="store_true", help="with --replace: set the new ads ACTIVE (owner's go needed)")
    a = ap.parse_args()
    content = json.loads(Path(a.content).read_text())
    ads, warns = render(content)
    check(content, ads)
    aset, tid, pid = content["adset"], content["test_id"], content["product_id"]
    cbo = content["campaign"].get("daily_budget_usd")
    budget = (f"CBO ${cbo}/day shared by {len(ads)} ad sets" if cbo else
              f"ABO {len(ads)} ad sets x ${aset['daily_budget_usd']}/day (= ${aset['daily_budget_usd'] * len(ads)}/day when all run)")
    print(f"{tid}: 1 campaign (PAUSED) · {budget} · {'/'.join(aset['countries'])} {aset['age_min']}-{aset['age_max']} · "
          f"{aset['optimization_goal']} {aset.get('custom_event_type', '')} · placements {aset.get('placements') or 'Advantage+ (automatic)'}")
    for ad in ads:
        print(f"  {ad['label']} | {ad.get('adset_name') or ad['label']} | {ad['headline']} | {ad.get('product_url', content['product_url'])} | "
              f"{len(bodies(ad))} text(s) · 9:16 {Path(ad['video_916']).name} · 4:5 {Path(ad['video_45']).name} | Advantage+ creative {'ON' if auto_on(content, ad) else 'OFF'} · "
              f"Advantage+ audience {'ON' if targeting_for(aset, ad)['targeting_automation']['advantage_audience'] else 'OFF'}")
    for w in warns:
        print("  warn:", w)
    if not a.execute:
        print("dry run: nothing written. Add --execute (and --limit 1 for a first check).")
        return 0

    env = U.load_env(U.ENV_PATH)
    # Owner 2026-12-31: "setup on account PHotofigure - 01". A campaign file may name its account by env keys:
    # "ad_account": {"token_env": ..., "account_env": ..., "app_secret_env": ...}; default = the main system user.
    acc = content.get("ad_account") or {}
    up = U.Uploader(env[acc.get("token_env", "META_SYSTEM_USER_TOKEN")], env[acc.get("account_env", "META_AD_ACCOUNT_ID")],
                    env.get("META_API_VERSION", "v26.0"), env.get(acc["app_secret_env"]) if acc.get("app_secret_env") else None)
    U.REPORTS.mkdir(exist_ok=True)
    state_p = state_dir(a.content, content) / f"{tid}-draft-ids.json"
    st = json.loads(state_p.read_text()) if state_p.exists() else {"test_id": tid, "ads": {}}
    save = lambda: state_p.write_text(json.dumps(st, indent=2))
    if not st.get("campaign_id"):
        camp = {"name": content["campaign"].get("name") or f"{pid} | {content['product_name']} | {content['campaign_suffix']}",
                "objective": content["campaign"]["objective"], "status": "PAUSED", "special_ad_categories": "[]"}
        camp.update({"daily_budget": int(cbo * 100), "bid_strategy": aset["bid_strategy"]} if cbo else
                    {"is_adset_budget_sharing_enabled": "false"})
        st["campaign_id"] = up._req(f"{up.a}/campaigns", camp)["id"]
        save()
        print("campaign", st["campaign_id"])
    made = 0
    if a.replace:
        for key in a.replace:
            ad = next((x for x in ads if x["label"] == key), None)
            rec = st["ads"].get(key, {})
            if ad is None or not rec.get("ad_id"):
                sys.exit(f"{key}: not in this campaign file or not built")
            stem, _, ver = key.rpartition("_v")
            new_key = f"{stem}_v{int(ver) + 1:02d}"
            if new_key in st["ads"] and st["ads"][new_key].get("ad_id"):
                print(f"  {new_key} already built (ad {st['ads'][new_key]['ad_id']}); skipped")
                continue
            thumbs = {r: up.preferred_thumb(rec["video_ids"][r]) for r in ("916", "45")}
            new_cr = up._req(f"{up.a}/adcreatives", creative_spec(content, dict(ad, label=new_key), rec["video_ids"], thumbs))["id"]
            new_ad = up._req(f"{up.a}/ads", {"name": new_key, "adset_id": rec["adset_id"], "status": "ACTIVE" if a.activate else "PAUSED",
                                             "creative": json.dumps({"creative_id": new_cr})})["id"]
            st["ads"][new_key] = {"adset_id": rec["adset_id"], "video_ids": rec["video_ids"], "creative_id": new_cr, "ad_id": new_ad,
                                  "replaces": {"ad": key, "ad_id": rec["ad_id"], "creative_id": rec["creative_id"]}}
            rec["replaced_by"] = new_key
            save()
            c = up.get(new_cr, {"fields": "degrees_of_freedom_spec,asset_feed_spec{bodies,titles}"})
            on = sum(v.get("enroll_status") == "OPT_IN" for v in c.get("degrees_of_freedom_spec", {}).get("creative_features_spec", {}).values())
            ad_now = up.get(new_ad, {"fields": "status,effective_status"})
            print(f"  ✓ {new_key} ad={new_ad} {ad_now.get('status')}/{ad_now.get('effective_status')} creative={new_cr} · "
                  f"{len(c.get('asset_feed_spec', {}).get('bodies', []))} texts · {on} features on · replaces {key} ({rec['ad_id']}, left as is)")
        print(f"state -> {state_p}")
        return 0
    if a.update_copy:
        for ad in ads:
            key = ad["label"]
            rec = st["ads"].get(key, {})
            if not rec.get("ad_id"):
                sys.exit(f"{key}: not built yet; run without --update-copy first")
            cur = up.get(rec["creative_id"], {"fields": "asset_feed_spec{bodies,titles,descriptions,link_urls}"}).get("asset_feed_spec", {})
            link = ad.get("product_url", content["product_url"])
            if ([b["text"] for b in cur.get("bodies", [])] == bodies(ad) and [t["text"] for t in cur.get("titles", [])] == [ad["headline"]]
                    and [u.get("website_url") for u in cur.get("link_urls", [])] == [link]):
                continue                     # already on this copy and link
            if a.limit is not None and made >= a.limit:
                break
            thumbs = {r: up.preferred_thumb(rec["video_ids"][r]) for r in ("916", "45")}
            new_cr = up._req(f"{up.a}/adcreatives", creative_spec(content, ad, rec["video_ids"], thumbs))["id"]
            up._req(rec["ad_id"], {"creative": json.dumps({"creative_id": new_cr})})
            rec.setdefault("old_creatives", []).append(rec["creative_id"])
            rec["creative_id"] = new_cr
            save()
            made += 1
            c = up.get(new_cr, {"fields": "degrees_of_freedom_spec,asset_feed_spec{bodies,titles,descriptions,asset_customization_rules}"})
            afs = c.get("asset_feed_spec", {})
            on = sorted(k for k, v in c.get("degrees_of_freedom_spec", {}).get("creative_features_spec", {}).items() if v.get("enroll_status") != "OPT_OUT")
            ad_now = up.get(rec["ad_id"], {"fields": "status,creative"})
            print(f"  ✓ {key} ad={rec['ad_id']} {ad_now['status']} creative={new_cr} (ad points to it: {ad_now['creative']['id'] == new_cr}) · "
                  f"headline {afs['titles'][0]['text']!r} · {len(afs.get('asset_customization_rules', []))} placement rules · not opted out: {on or 'none'}")
        print(f"state -> {state_p}")
        return 0
    for ad in ads:
        key = ad["label"]
        rec = st["ads"].setdefault(key, {})
        if rec.get("ad_id"):
            continue
        if a.limit is not None and made >= a.limit:
            break
        if not rec.get("adset_id"):
            adset = {"name": ad.get("adset_name") or key, "campaign_id": st["campaign_id"], "status": "PAUSED",
                     "billing_event": "IMPRESSIONS", "optimization_goal": aset["optimization_goal"],
                     "promoted_object": json.dumps({"pixel_id": aset["pixel_id"], "custom_event_type": aset["custom_event_type"]}),
                     "targeting": json.dumps(targeting_for(aset, ad))}
            if aset.get("start_time"):       # set at creation: Meta refuses to move a start time once it has passed
                adset["start_time"] = aset["start_time"]
            if not cbo:
                adset.update({"daily_budget": int(aset["daily_budget_usd"] * 100), "bid_strategy": aset["bid_strategy"]})
            rec["adset_id"] = up._req(f"{up.a}/adsets", adset)["id"]
            save()
        vids, thumbs = rec.setdefault("video_ids", {}), {}
        for r in ("916", "45"):
            if not vids.get(r):
                vids[r] = up.upload_video(str(U.REPO / ad[f"video_{r}"]), Path(ad[f"video_{r}"]).stem)
                save()
            thumbs[r] = up.preferred_thumb(vids[r])
        if not rec.get("creative_id"):
            rec["creative_id"] = up._req(f"{up.a}/adcreatives", creative_spec(content, ad, vids, thumbs))["id"]
            save()
        rec["ad_id"] = up._req(f"{up.a}/ads", {"name": key, "adset_id": rec["adset_id"], "status": "PAUSED",
                                                "creative": json.dumps({"creative_id": rec["creative_id"]})})["id"]
        save()
        made += 1
        # read back: enhancements must all be OPT_OUT, both videos placed
        c = up.get(rec["creative_id"], {"fields": "degrees_of_freedom_spec,asset_feed_spec{asset_customization_rules,videos}"})
        cfs = (c.get("degrees_of_freedom_spec") or {}).get("creative_features_spec", {})
        on = sorted(k for k, v in cfs.items() if v.get("enroll_status") != "OPT_OUT")
        rules = len((c.get("asset_feed_spec") or {}).get("asset_customization_rules", []))
        print(f"  ✓ {key} ad={rec['ad_id']} · {len(cfs)} features, not opted out: {on or 'none'} · {rules} placement rules")
    acct = up.a.replace("act_", "")
    print(f"state -> {state_p}\nReview: https://adsmanager.facebook.com/adsmanager/manage/ads?act={acct}&selected_campaign_ids={st['campaign_id']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
