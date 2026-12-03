# 2026-12-02 → 12-03: MJ4U-003 C0 — last frames, all clips, first 35 s cuts — FULL LOG

Self-contained. Detailed state: `marketing/facebook-ads/MJ4U-003-C0/PLENX-BATCH-STATUS.md` (read its "Update" sections in order; the newest are at the bottom, above "Open decision").

## 1. What got done
- **Frames:** K03 S2 (Seedream `FF-S2-v7`) and B4 (Seedream `FF-B4-v6`), K11 HB1 (GPT Image 2). All C0 frames approved; `FINAL/` folders updated.
- **Clip prompts:** all locked camera (Omni Flash turns "slow push-in" into ~2x zoom); every push-in is done in the edit. Product lock wording at the end of every prompt.
- **Clips (PlenxAI Omni Flash 1.2, ~32–48 cr each):** K03 6, K21 8, K01 6, K09 7, K11 6, plus retakes. Every clip checked by Claude (frame sheets) before the owner saw anything.
- **35 s rough cuts (9:16, placeholder music), in `products/.../<K>/gatec/cuts/`:** K01-B, K03-A/B, K06-A/B (earlier), K09-B, K11-A/B, K21-A/B. Builders: `marketing/facebook-ads/MJ4U-003-C0/<K>/plenx-build/rough_<k>_plenx.py` (K03/K21/caption helper need `~/.local/share/rea-video/.venv/bin/python3` for OpenCV).

## 2. Owner rulings this session (all also in CLAUDE.md or the status file)
- **Product only where the story gives it a reason** (new hard rule). K01 2a rebuilt with no panel; K01 hook A (Mom kneeling with the panel behind the bowl) dropped; K09 hook A's S1A dropped (now opens on the kids in the car).
- **K01 2a memory:** Maple as a black-and-white, 70 % see-through memory lying in the sun patch for the whole shot, Sam passing in front. Built by layering, not generation: `clips/CLIP-2a-v2-memory-bw2.mp4` (Maple cut out from a GPT Image 2 green-screen edit; differencing two generations cut her face).
- **K21 neighbour in the window:** must clearly be the Black neighbour (C2), alive (a frozen still "looks like a ghost"), sad and watching the porch (not waving: the captions pay her smile off at the end), and blurred like the house in A1. Method: animate the window area alone at full size, composite back with a feathered mask.
- **K11:** a human mug next to the dog's cushion reads as the dog's cup → she now carries the mug to her husband (B2). Never ask the video model for coloured light on surfaces (it drew floating streaks); add any wash in the edit.
- **K09:** grandpa must stay East Asian: his face must be clearly visible in every start frame or the model re-invents him (S2/S7 rebuilt as v3). Kids must not hand the gift across the room.
- **K21:** no one holds the panel like a baby while walking → carried at the side by its edge (rule added to "Lock the product").
- **Captions never cover a face or the product:** place per card in a top or lower safe zone by face/product detection, never one fixed band.
- **QA is Claude's job:** never ask the owner to review clips one by one; show finished results; video as a playable reel or the cut, never a contact sheet.

## 3. In flight at handoff (background agents in the ended session; their files may or may not exist)
1. **Caption re-placement in all 10 cuts** (editor agent). Check `<K>/plenx-build/rough-captions-layout.json` for per-card zones and the cuts' timestamps. If not done, redo it from the CLAUDE.md caption rule.
2. **K21 natural hold** (agent): new frames `K21/gatec/plenx-build/KIE-GPT2-<A1|A2|B1|B2|S2>-hold.png`, clips `clips/CLIP-<shot>-hold.mp4`, window neighbour redone, K21 cuts rebuilt. Budget capped at 120 kie + 500 PlenxAI credits. Verify the hold is natural in every shot.
3. **K11 B2 → owner 2026-12-03: no cups; she carries Daisy's empty dog bowl (or a toy) and sets it next to the cushion.** Agent started: frame `KIE-GPT2-B2-bowl.png`, clip `clips/CLIP-B2-bowl.mp4`, then K11-A/B re-cut. Older note: `clips/CLIP-B2-t3.mp4` has the right action (mug to husband) but a jug and cup pop onto the ledge's left end at ~2.5–5.0 s. Options: (a) retake with a first+last frame pair of the bare ledge, (b) a careful roto patch, (c) use only 5.0–7.8 s. Then rebuild K11-A/B with it (the caption agent may have used the old B2 = rejected: mug by the cushion).

4. **K11 B2 bowl: DONE** (2026-12-03): `KIE-GPT2-B2-bowl.png` + `clips/CLIP-B2-bowl.mp4` (bowl lands at the cushion's left corner), K11-A/B rebuilt; details in PLENX-BATCH-STATUS.md.

## 4. Next
- Finish section 3; then open every final cut for the owner (`open`), no review lists.
- K09 arm A hook: owner to pick (recommended: open on S6, grandpa laughing with it held up, so "Grandpa knew those ears right away" matches the screen).
- Music licence (all cuts use the MJ4U-133 placeholder bed), 4:5 versions, then upload/launch per the plan page.
- PlenxAI often returns 720p (charges 32 cr). Fine for layers; check softness in main shots.

## 5. Spend (ledger is authoritative)
Roughly 2,000 PlenxAI credits and ~150 kie credits this session, including rejected takes (all logged with reasons).

## 6. Late owner ruling: no stock sighs, varied emotion (2026-12-03)
Every final clip prompt in K01/K03/K09/K21 contains breath/sigh wording and the same "emotional pacing" opener, so people sigh in every shot. K11 is being redone first as the test (agent; `*-nosigh.json` prompts, clips `*-nosigh.mp4`). **Next:** once K11 passes, rewrite the other ~26 final clip prompts (list = `products/.../_FINAL-CLIPS/`) with one beat-appropriate emotion each and no breath wording, regenerate (~1,250 PlenxAI cr), check, rebuild all cuts, refresh `_FINAL-CLIPS`, open the cuts. Rule now in CLAUDE.md.
- **Status (2026-12-03, later): prompts written, run BLOCKED.** All 26 `CLIP-<clip>-emo.json` jobs are ready (see PLENX-BATCH-STATUS.md, last update). PlenxAI rejected them for insufficient credits after the first three; nothing generated, cuts unchanged. Needs a top-up of ~1,500 cr, then run, check, composites, rebuild, `_FINAL-CLIPS`.

## 7. Owner: scenes too static, no emotion (2026-12-03, last)
Cause: I locked the camera on every clip (Omni Flash over-zoomed) and capped edit zooms at 1.08x, against our own research (`research/reference/video-team/role-research/05-visual-director.md` a5/c2: every shot names ONE move with speed, direction, end state; `seedance-prompt-method.md` "Naming the move" + `motion-prompt` skill IDs; routing table: big camera moves → Seedance 2.0 Mini). Plan: (1) real named moves on shots where the panel is hung or not in hands (dolly-in on faces as the emotion lands, rack focus panel→person, gentle handheld, crane up on finales) routed to Seedance Mini; (2) closer shot sizes (face CUs) on the emotional beats; (3) bolder edit pushes (1.15–1.25x) timed to captions on held shots; (4) fold into the no-sigh regen (`CLIP-*-emo.json`, 26 prompts, commit 0cf02c8) so it is paid once. **Test one shot first** (K09 S6 grandpa laugh: push-in to CU, Seedance Mini vs Omni Flash), then the batch. **Blocked: PlenxAI out of credits** (owner asked to top up ~2,000 cr). One PlenxAI job failed and should be refunded: task 59b0808c-0669-4e20-aeb7-55d70eb8481d.

- Camera research done: `research/reference/camera-and-transitions-2026-12.md` (which beats move, push sizes, transitions; 3 of 9 shots move). K09 plan: `marketing/facebook-ads/MJ4U-003-C0/K09/camera-plan.md`. One-shot test K09 S6 on H3 (generated slow dolly-in, $0.20, 1 take) held identity and panel size: `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K09/gatec/plenx-build/clips/CLIP-S6-cam-test.mp4`. Next: apply the plan in `rough_k09_plenx.py` (edit pushes on S1B and S8 only, S3/S4 locked, S7 to S8 dissolve + J-cut) and show the owner the cut.
- Owner on the S6 H3 push test: "Did you include lighting? ... not just a slight zoom-in; it makes no impact." Fuller rulebook written: `research/reference/cinematography-for-ai-ads-2026-12.md` (beat -> shot size, angle, move, light setup, transition; lighting and move prompt templates; routing per move; evidence with sources). The old camera doc now points to it.
- Cine test, K09 S6 (one shot, same beat): `marketing/facebook-ads/MJ4U-003-C0/K09/plenx-build/S6-CINE-TEST.md`. Start frame relit with GPT Image 2 on kie (low warm window sun behind him: rim on hair, light glowing through the panel, soft wall bounce fill). Clip on Kling 3.0 (`kling-3.0/video`, std 720p, no audio, $0.3775): push-in past the foreground fern, medium shot to medium close-up. Take 1 (20-degree arc) moved too little; take 2 kept. Result `.../K09/gatec/plenx-build/clips/CLIP-S6-cine-test.mp4`, side by side with the old H3 push `CLIP-S6-cine-vs-old.mp4`. Spend $0.90 (2 images, 2 clips). Kling 3.0 is not yet in the routing table as a default: one shot passed, it needs a second shot before it becomes a row.
- Realism pass (owner: "motion blur, camera blur, camera shaking"): rules, limits, order and evidence in `research/reference/cinematography-for-ai-ads-2026-12.md` section 1.8 (evidence 2.6). Free local script `marketing/facebook-ads/MJ4U-003-C0/realism_pass.py` (shake per shot, shutter blur, halation, radial CA, vignette, grade, grain). Demo on K09 S6: `.../K09/gatec/plenx-build/clips/CLIP-S6-cine-realism.mp4`, side by side `CLIP-S6-realism-vs-plain.mp4`. Panel stays crisp; owner verdict pending.
