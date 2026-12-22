# BUILD-LOG: photofigure.net figure replication

> 2026-12-22: PFN-DL-C0 (below) was built on the WRONG reference (Download.mp4). The owner's reference is the @thefigurinestudio video (hand lifts the figure out of water). Rebuild: PFN-FS-C0, section at the end. The $1.11 DL spend counts as waste.

## PFN-DL-C0 (wrong reference)

Time in UTC. Owner-waiting time is logged separately. Cost from `python3 scripts/waste_report.py PFN-DL-C0` (ledger test_id PFN-DL-C0, product_id PFN-FIGURE).

| Stage | Start | End | Working time | Owner wait | Jobs | Cost | Notes |
|---|---|---|---|---|---|---|---|
| Analysis (frame-by-frame + plan) | 2026-12-22 (earlier session) | 2026-12-22 | ~15 min | - | 0 | $0 | ANALYSIS-Download-figurine-memories3d.md |
| Inputs from shopify-live-previewer session | - | 2026-12-22T04:47:55Z | - | yes | 0 | $0 | figure-front-2048.png (AI render, owner-approved, front only, ~12 cm), source-photo, figure-prompt.txt |
| Captions + shot plan | 2026-12-22T05:11Z | 05:12Z | ~1 min | - | 0 | $0 | captions per owner ruling; `PFN-DL-C0/PLAN.md` (move, model, words per job) |
| Frames + frame gate (PlenxAI NBP) | 05:12Z | 05:21Z | ~9 min | - | 7 | $0.06 | S4/S5 t1 rejected: figure lost its bench; r2 with a bench lock line passed. S1 t1, S2 t1, S3 t1 passed |
| Clips (BOTSD sd25hd, 5 s) | 05:16Z | 05:26Z | ~10 min | - | 5 | $1.05 | S1 t1 rejected (close-up turned the figure into a real man and dog); r2 = one wide shot, used 0-4.0 s. S2, S3, S4 first take |
| Edit (9:16 + 4:5) | 05:25Z | 05:28Z | ~3 min | - | 0 | $0 | `_build/build_cut.py` + `recipe.json`; logo multiply-blended on the plain box in the end-card still; music reused (AI Lyria, K09) |
| Final QA (self) | 05:27Z | 05:29Z | ~2 min | - | 0 | $0 | contact sheets both formats, 2x crops, captions clear of faces and figure, 16.2 s, -14.9 LUFS |
| **Total** | 05:11Z | 05:29Z | **~18 min build** (+ ~15 min reading docs/setup before 05:11Z) | 0 | 12 | **$1.11** | waste $0.22 (20%): 2 frames, 1 clip |

## Owner rulings and extra inputs (2026-12-22)
- Captions keep the original's first-person daughter voice, as an acted creator-style ad: "My dad never stopped missing Henry… ❤️" / "So I turned their favorite photo into this. 🥺" / "When he saw them together again… he broke down." / "Get yours in my profile ❤️" (the figure IS made from a photo, so "photo" is true here).
- Gift-box branding from the other session: inputs/photofigure-italianno-red.svg/.png (box lid, large) and photofigure-italianno-small-red.svg/.png (box side, sticker, card). Use the SVG, keep clear space ≥ the capital P's height, never redraw the lettering; box colours cream #FAF7F0, dark #1E2525. Logo goes on the box in the edit (it is text: never let a generator draw it). Details: inputs/INPUTS-FROM-PFN.md.

## Result v01 (2026-12-22)
- Cuts: `PFN-DL-C0/cuts/PFN-DL-C0_DL1_916_v01.mp4` (1080x1920) and `PFN-DL-C0_DL1_45_v01.mp4` (1080x1350), 16.2 s, 30 fps.
- Shots map 1:1 to the original: gel break-out 0-4.0 · dad opens box, hand to mouth 4.0-8.0 · cries, daughter hugs 8.0-11.4 · figure held before the photo 11.4-13.8 · figure beside the photo + branded box 13.8-16.2.
- Music: AI-generated Lyria 3.5 (AtlasCloud prediction of `MJ4U-003-C0/_MUSIC/K09-lyria.mp3`), offset 36 s, licence = owner manual pass (E70 rule).
- Known limits: the end card is a still with a 1.00-1.04 push (keeps the logo locked); the 4:5 end card crops the faces out of the background photo; loudness -14.9 LUFS (target -16, single-pass).
- Rebuild: `cd PFN-DL-C0/_build && ~/.local/share/rea-video/.venv/bin/python3 build_cut.py recipe.json sheet`.

## PFN-FS-C0 (@thefigurinestudio reference, the right one)
Plan and product lock: `PFN-FS-C0/PLAN.md`. Ledger test_id PFN-FS-C0.

| Stage | Start | End | Working time | Owner wait | Jobs | Cost | Notes |
|---|---|---|---|---|---|---|---|
| Plan + gift box design | 05:35Z | 05:37Z | ~2 min | - | 0 | $0 | owner notes: gradual reveal, designed elegant box |
| Frames + gate (NBP) | 05:36Z | 05:44Z | ~8 min | - | 9 | $0.10 | rejected 4: S1 t1/r2 water see-through, figure visible (fixed by an edit making the water opaque); S2 t1 real paint brand labels; S3 t1 box still tied shut |
| Clips (BOTSD sd25hd) | 05:41Z | 05:47Z | ~6 min | - | 3 | $0.73 | all first take: S1 6 s gradual lift, S2 6 s painting, S3 5 s widow (jump cut in edit) |
| Edit (9:16 + 4:5) | 05:46Z | 05:48Z | ~2 min | - | 0 | $0 | reference caption style (white rounded boxes); logo multiply-blended on the designed lid; end card = still + push 1.00-1.08 |
| QA (self) | 05:47Z | 05:49Z | ~2 min | - | 0 | $0 | captions moved off the gift box and the base; 17.8 s; -14.7 LUFS |
| **Total** | 05:35Z | 05:49Z | **~14 min** | 0 | 12 | **$0.84** | waste $0.05 (5%). Plus the wrong-reference DL build $1.11 |

Result v01: `PFN-FS-C0/cuts/PFN-FS-C0_FS1_916_v01.mp4` and `_45_v01.mp4`, 17.8 s. Captions are the reference's maker-voice story ("Her husband and dog were killed in a car accident"), owner may want to change the wording (edit only, $0). Music: AI Lyria K09 track, offset 34 s. Rebuild: `cd PFN-FS-C0/_build && ~/.local/share/rea-video/.venv/bin/python3 build_cut.py recipe.json sheet`.

### PFN-FS-C0 v04 (2026-12-22, owner feedback round)
Owner notes: box and logo too simple (asked for options), widow → end cut abrupt, follow the research (captions readable, scene lengths, camera angles and moves), missing the reference's "figure beside the photo, camera moves around it" shot.
- Box: 5 designs (`box-options/BOX-OPTIONS-SHEET.jpg`): owner picked C (red window box), then C2 (painted garden back wall over the empty back). Logo is the real wordmark, foil-stamped look (`_build/foil_logo.py`: brand red + 1 px deboss + sheen), composited, never generated.
- Captions rewritten to §2a (video-team README): 8 cards, each ≤8 words, ≤2.5 w/s, ≥0.5+0.33 s/word, 44 words in 26.4 s (1.67 w/s), placed per shot clear of faces, the figure and the box, never in the bottom 350 px. "Killed in a car accident" softened to "lost".
- Camera (camera-and-transitions + cinematography docs): 9 shots, angle changes at every cut, moving shots = hook lift, painting push, 12% edit push on her reaction (turn), 8% push on the peak, 30° arc on the proof shot; still beats locked (ACK-OPENMOVE per job). Hook cut at 2.5 s, peak is the longest shot (4.4 s at 16-20 s), one 0.4 s dissolve (peak → proof, a time jump), music swell lands on the peak (Lyria K09 offset 30 s).
- Realism pass (`marketing/facebook-ads/MJ4U-003-C0/realism_pass.py`) on every clip, 24 fps, light shake on the two widow push shots only. -16.0 LUFS.
- Cuts: `PFN-FS-C0/cuts/PFN-FS-C0_FS1_916_v04.mp4`, `_45_v04.mp4` (26.4 s). Older versions in `cuts/_old/`.
- Test total (frames, clips, box options): $2.46, 34 jobs, waste $0.51 (21%). Build v03-v04 ~05:55Z-06:33Z.

### PFN-FS-C0 v05 (2026-12-22): reference shot list 1:1
Owner: "replicate the ref video exactly", box ridiculously big, one crying shot only (sofa, figure on her lap facing her), scene 1 one continuous lift, show every frame before rendering.
- Shots = reference: lift out of water 0-5.6 (one clip) · brush painting 5.6-11.4 · widow on sofa crying over the figure on her lap 11.4-13.9 (reference jump cut inside) · figure beside the framed photo, camera arcs 13.9-18.1 (ends the video). Removed: dripping insert, OTS photo shot, 3 extra widow shots, box end card (all invented, logged rejected).
- Frames shown to the owner before the one new clip (qa/V05-FRAMES-FOR-OWNER.jpg); widow frame took 5 edits (box size, figure facing her, box removed).
- Cuts: `PFN-FS-C0/cuts/PFN-FS-C0_FS1_916_v05.mp4`, `_45_v05.mp4`, 18.1 s, -16.2 LUFS, captions per §2a.
- Test total $2.73, 40 jobs, waste $1.59 (58%): the invented v03/v04 shots and box iterations. Rule added to CLAUDE.md ("Replicate the reference" = shot list 1:1).

### PFN-FS-C0 v07 APPROVED by the owner (2026-12-22)
Cuts: `PFN-FS-C0/cuts/PFN-FS-C0_FS1_916_v07.mp4`, `_45_v07.mp4` (21.1 s): lift out of water · brush painting · widow with the figure on her lap · figure beside the framed photo (orbit) · gift box end shot at golden hour (orbit #030, #103, #105), dissolves 0.4 s + 0.6 s into the last two shots. Box end clip $0.21. Gate: `PFN-FS-C0/GATE.md` (all ticked, owner go). Not committed, not uploaded.

### PFN-FS-C0 v08 and PFN-DL-C0 v06 APPROVED by the owner (2026-12-22)
Owner: "jelly peeling and water lifting both ok". Openings replaced by owner-run BOTSD web video edits (Seedance 2.6 edit mode, ~20 P each). Cuts: `PFN-FS-C0/cuts/PFN-FS-C0_FS1_{916,45}_v08.mp4` (20.5 s), `PFN-DL-C0/cuts/PFN-DL-C0_DL1_{916,45}_v06.mp4` (16.2 s). Not uploaded.
