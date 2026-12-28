-- 016 (2026-12-28): reference videos and the remakes built from them.
-- Owner 2026-12-28: "we should have a way to code these video remakes, the current naming too confusing", "source video
-- should be unique", "all pass1 and pass2 video should be save to database and matching with what videos based on it".
-- Codes (engine/ref_videos.py, the one place they are made):
--   ref_code     platform + last 8 characters of the platform's video id: TT87998990 (TikTok 7625012189987998990).
--                8, not 6: two different videos in the 568 pulled by 2026-12-28 already share a 6-digit tail.
--   remake_code  <STORE>-RM-<ref_code>-<n>[v<k>]: PF-RM-TT87998990-1. n = nth remake of that source (a different
--                figure or story), v<k> = a rebuild of the same remake. Ad names start with the remake code.
-- Canonical data = git CSVs (_ledgers/ref_videos.csv, _ledgers/remakes.csv), loaded by db_sync.py seed.
-- Same decisions as 001-015: natural text keys (they travel in ad names), RESTRICT FKs, no soft delete, RLS read for viewers.

create table ref_videos (                        -- one row per reference video we pulled or downloaded
  ref_code          text primary key constraint ref_videos_code_check check (ref_code ~ '^(TT|IG|YT|FB)[A-Za-z0-9_-]{8}$'),
  platform          text not null constraint ref_videos_platform_check check (platform in ('tiktok','instagram','youtube','facebook')),
  platform_video_id text not null,
  url               text not null,
  author            text,
  caption           text,
  what              text,                        -- one line: what happens (our words)
  views bigint, likes bigint, shares bigint, comments bigint,
  length_s          numeric,
  posted_on         date,
  batch             text not null,               -- pass1 | pass2 | energetic-2026-12-28 | shortlist | ...
  batch_no          int,                         -- the # in that batch's README, when it has one
  status            text not null default 'pulled' constraint ref_videos_status_check
                    check (status in ('pulled','downloaded','skipped','remade')),
  local_file        text,                        -- path under the PhotoFigure hub (media is not in git)
  notes             text,
  created_at        timestamptz not null default now(),
  updated_at        timestamptz not null default now(),
  constraint ref_videos_platform_video_key unique (platform, platform_video_id)
);

create table remakes (                           -- one row per remake (a swap build of one reference video)
  remake_code  text primary key constraint remakes_code_check check (remake_code ~ '^[A-Z]{2,4}-RM-[A-Za-z0-9_-]{10}-\d+(v\d+)?$'),
  ref_code     text not null references ref_videos(ref_code) on delete restrict,   -- the code embeds it; a build with an unrecorded source gets no code until it is found
  store        text not null constraint remakes_store_check check (store in ('PF','PFIO','MJ')),
  title        text not null,                    -- short human tag, also the folder suffix: son-anniversary
  figure       text,
  cast_desc    text,
  room         text,
  build_path   text,                             -- folder under the store hub (e.g. ads/builds/<code>_<title>)
  legacy_name  text,                             -- the old build name, for builds made before 2026-12-28
  status       text not null default 'building' constraint remakes_status_check
               check (status in ('building','approved','live','paused','killed','parked')),
  notes        text,
  created_at   timestamptz not null default now(),
  updated_at   timestamptz not null default now()
);
create index idx_remakes_ref_code on remakes(ref_code);

alter table ads add column remake_code text references remakes(remake_code) on delete restrict;
create index idx_ads_remake_code on ads(remake_code);

create trigger ref_videos_updated_at before update on ref_videos for each row execute function set_updated_at();
create trigger remakes_updated_at    before update on remakes    for each row execute function set_updated_at();

alter table ref_videos enable row level security;
alter table remakes    enable row level security;
create policy ref_videos_viewer_read on ref_videos for select to authenticated using ((select private.is_dashboard_viewer()));
create policy remakes_viewer_read    on remakes    for select to authenticated using ((select private.is_dashboard_viewer()));
