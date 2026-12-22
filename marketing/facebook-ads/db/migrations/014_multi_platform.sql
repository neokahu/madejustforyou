-- 014 (2026-12-22): results from more than one ad platform (TikTok next to Meta).
-- One ad build (ad_key) can run on several platforms. Daily results are keyed by (platform, platform's ad id, date).
-- Each platform measures the scroll-stop differently, so the typed transform fills two generic columns:
--   hook_views: Meta 3-second views, TikTok 2-second views   (hook rate = hook_views / impressions)
--   hold_views: Meta ThruPlays,      TikTok 6-second views   (hold rate = hold_views / hook_views)
-- Never compare a Meta hook rate with a TikTok one: the definitions differ. Hook Lab shows one platform at a time.

alter table ad_metrics_daily rename column meta_ad_id to platform_ad_id;
alter table ad_metrics_daily add column platform text not null default 'meta'
  constraint ad_metrics_daily_platform_check check (platform in ('meta', 'tiktok'));
alter table ad_metrics_daily drop constraint ad_metrics_daily_pkey;
alter table ad_metrics_daily add constraint ad_metrics_daily_pkey primary key (platform, platform_ad_id, date);
alter table ad_metrics_daily
  add column hook_views int, add column hold_views int,           -- generic, see above
  add column video_2s int, add column video_6s int,               -- TikTok only (null on Meta rows)
  add column currency text;
alter table ad_metrics_daily alter column video_3s drop default, alter column thruplays drop default,
  alter column video_p95 drop default;                            -- TikTok has none of these: null, not 0
update ad_metrics_daily set hook_views = video_3s, hold_views = thruplays where platform = 'meta';

-- The platform's own record of each ad (status, cover image, preview). Meta keeps its media on `ads` (008) for now.
create table platform_ads (
  platform       text not null constraint platform_ads_platform_check check (platform in ('meta', 'tiktok')),
  platform_ad_id text not null,
  ad_key         text not null constraint platform_ads_ad_key_fkey references ads (ad_key) on delete restrict,
  account_id     text,
  ad_name        text,
  campaign_id    text,
  adgroup_id     text,
  status         text,
  video_id       text,
  thumbnail_url  text,     -- signed URLs that expire: the daily job refreshes them
  preview_url    text,
  video_length_s numeric,
  raw            jsonb,    -- full ad object as the platform returned it
  refreshed_at   timestamptz not null default now(),
  constraint platform_ads_pkey primary key (platform, platform_ad_id));
create index idx_platform_ads_ad_key on platform_ads (ad_key);
alter table platform_ads enable row level security;
create policy platform_ads_viewer_read on platform_ads for select to authenticated using ((select private.is_dashboard_viewer()));

-- ad_performance sums Meta definitions (video_3s, thruplays): keep it Meta-only so TikTok impressions don't dilute its rates.
-- Same columns, so dependent views (ad_dimension_long, code_cooccurrence) stay as they are.
create or replace view ad_performance with (security_invoker = true) as
SELECT a.ad_key, a.product_id, a.test_id, a.cell_id, a.hook_id, a.concept_code, a.variant, a.version, a.length_s, a.has_vo,
    a.caption_style, a.structure_desc, a.ai_people, a.meta_ad_id, a.launched_on, a.notes, a.created_at, a.updated_at,
    a.meta_ad_name, a.meta_status, a.preview_url, a.post_url, a.video_url, a.thumbnail_url, a.video_length_s,
    a.media_refreshed_at, a.concept_id, a.execution_id,
    k.name AS concept_name, k.angle, k.buyer_role, k.recipient, k.occasion, (k.recipient || '×'::text) || k.occasion AS cep,
    k.reason_line, x.structure, x.pov, x.proof, x.proof_2, x.prod_format, x.reveal, x.register, x.is_bundle,
    h.arm, h.arm_axis, h.format, h.trigger, h.trigger_2, h.primitives, h.mechanism, h.caption AS hook_caption,
    h.f1_subject, h.shot_size, h.onset, h.caption_type, h.caption_band, h.audio_cue_type, h.product_vis, h.people_f1,
    c.round_type, c.axis,
    min(m.date) AS first_day, max(m.date) AS last_day, count(m.date) AS days,
    COALESCE(sum(m.impressions), 0::bigint) AS impressions, COALESCE(sum(m.spend), 0::numeric) AS spend,
    COALESCE(sum(m.link_clicks), 0::bigint) AS link_clicks, COALESCE(sum(m.video_3s), 0::bigint) AS video_3s,
    COALESCE(sum(m.video_p50), 0::bigint) AS video_p50, COALESCE(sum(m.video_p100), 0::bigint) AS video_p100,
    COALESCE(sum(m.thruplays), 0::bigint) AS thruplays, COALESCE(sum(m.add_to_cart), 0::bigint) AS add_to_cart,
    COALESCE(sum(m.purchases), 0::bigint) AS purchases, COALESCE(sum(m.purchase_value), 0::numeric) AS purchase_value,
    sum(m.video_3s)::numeric / NULLIF(sum(m.impressions), 0)::numeric AS hook_rate,
    sum(m.thruplays)::numeric / NULLIF(sum(m.video_3s), 0)::numeric AS hold_rate,
    sum(m.link_clicks)::numeric / NULLIF(sum(m.impressions), 0)::numeric AS link_ctr,
    sum(m.spend) / NULLIF(sum(m.add_to_cart), 0)::numeric AS cost_per_atc,
    sum(m.purchase_value) / NULLIF(sum(m.spend), 0::numeric) AS roas
   FROM ads a
     LEFT JOIN concepts k ON k.concept_id = a.concept_id
     LEFT JOIN executions x ON x.execution_id = a.execution_id
     LEFT JOIN hooks h ON h.hook_id = a.hook_id
     LEFT JOIN cells c ON c.cell_id = a.cell_id
     LEFT JOIN ad_metrics_daily m ON m.ad_key = a.ad_key AND m.platform = 'meta'
  GROUP BY a.ad_key, k.concept_id, x.execution_id, h.hook_id, c.cell_id;
