# 2026-12-27: grandma rebuild (PFN-C02), key-frame swap locked to v1, T2 campaign draft

## ⏸ RESUME HERE
1. Owner review words on the PFN-C02 finals (pipeline stage review): hub `ads/builds/PFN-C02-GM-EVERYDAY/cuts/PFN-C02-grandma-FINAL-9x16.mp4`, `-4x5.mp4`.
2. Research (owner): "mở rộng tìm thêm dạng unboxing và khoe món đồ kiểu ấn tượng, chuyển cảnh có hiệu ứng, nhạc vui vui... đại khái 1 kiểu có năng lượng và gợi cảm hứng" = widen viral-reference research to impressive unboxing / product-reveal videos, effect transitions, upbeat music, energetic and inspiring. Put it in hub `ads/research/` next to `VIRAL-GIFT-VIDEOS-2026-12.md` (Tavily first).
3. Content Lab (content-automation-f9) got the keyframe-swap skill to check its remake workflow; reply pending.
4. T2 campaign stays PAUSED until the owner says.
5. Dog memorial suncatcher candidate (batch 1): hub `ads/research/downloads/pass1/TikTok_bellezabandcom_7225725551275805994.mp4` (dog-loss group gift, glass photo panel; easy swap to panel in a sunny window). Check the suncatcher product brief and a real >=1500 px photo first; load `keyframe-swap`.
6. Next remakes (owner 2026-12-28), PhotoFigure store, one session each (see keyframe-swap skill 'Running several remakes at once'); files in hub `ads/research/downloads/pass2/`: 02 itsmarleyx 7605335256308190477 (family grief 6 months after a loss, 7M views); 06 djchadmansfield 7625012189987998990 (son surprises mom on late dad's anniversary, 3M); 07 yasmindaoudd 7587881327035239702 (daughter gives her father a memory gift, 2.5M); 15 ennaeiluj.uut 7588210676200377620 (Christmas photo gift of a late loved one, 266K); 17 artinaperez 7640239707099548949 (pet gift, 316K). Per video: confirm the product and a real sharp product photo, cast and room before any spend.
7. Owner decision: delete the stray "chair C" line in `research/reference/PIPELINE-LESSONS.md` (logged by mistake).

## Achieved
- Finals 20.1 s (9:16 and 4:5): B1-B3, proof shot (v1 S4), end card A with the new figure; captions Set A "the laugh"; music Lyria take 1225 (Atlas job 35fb265ce4f64b1cab598066c058bd99). Scripts in the build: ending_build.py, captions.py, endcard.py, final_build.py, music_run.py.
- New figure (Grandpa scratching Golden Retriever "Buddy") via shopify-live-previewer; turntable views in `plates/turntable/`.
- T2 Meta campaign PAUSED, id 120254257759560556: 5 ad sets x $20/day (Control Advantage+ creative off; M, S1, S4, S6 on), Advantage+ audience and placements on all, UTM c-12572-1-v2. Ad ids, previews, Ads Manager links: hub `ads/tests/2026-12-T2-grandma-rebuild/README.md`.

## Lessons (all, incl. failed methods)
`research/reference/keyframe-swap-lessons-2026-12-27.md` (18 failed methods with owner words, process mistakes, what worked).

## Code
- Template lock: `scripts/pipeline/kf_templates.json`, `kf_job.py`, guard template_gate (PIPELINE-TEMPLATE); plus KEYBASE, BIG_SIZE_RE, source_time, turntable/ref_clip at frames, new_scene, clip_frame_width; `assemble_beats.py --size`. Selftest + verify pass.
- `upload_round.py` per-ad auto_enhancements / advantage_audience (31c05c7).
- Skill `.claude/skills/keyframe-swap/SKILL.md` (copy `exports/keyframe-swap/`); `~/Downloads/keyframe-swap` is the old version.
- Memory: Advantage+ placements always on.

## Cost (approx.)
PlenxAI ~160 credits (~$0.45), BOTSD ~430 P (~$7.5), Lyria $0.22, figure $0.18.

## Suggested skills
- `keyframe-swap`: before any swap / replicate / remake video work (load first).
- `session-handoff`: at the end.
