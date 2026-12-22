-- 015 (2026-12-22): the hook pipeline records why a hook was cut. hooks.csv uses these since the PFN-COUPLE-C0 build,
-- and the old check made every daily sync fail from 2026-12-18 (with the codebook row fixed the same day).
alter table hooks drop constraint hooks_status_check;
alter table hooks add constraint hooks_status_check check (status in
  ('candidate', 'cut', 'selected', 'reserve', 'parked', 'shipped', 'dropped_ideator', 'cut_critic', 'not_promoted_cold_read_fail'));
