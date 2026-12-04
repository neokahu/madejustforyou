# K11 final shot plan, arms A and B (35 s, 9:16)

2026-12-03. Same method as the owner-approved K09 arm B cine cut (`K09/camera-plan.md`). Rules: `research/reference/cinematography-for-ai-ads-2026-12.md` (beat table 1.2, light setups 1.3, angles 1.4, moves 1.5, transitions 1.6, realism 1.8) and `camera-and-transitions-2026-12.md` (move count, edit-push limits). Captions, story, cast, arms and shot order: unchanged from `plenx-recipe-35s.json` / `script.md` (word for word).

Owner rulings that bind this plan: no cups by Daisy's cushion (B2 = Ruth sets Daisy's empty bowl by the cushion; no mug in Ruth's hands anywhere near the cushion, so the B5a mug goes); never ask the video model for coloured light on surfaces (any wash is added in the edit); captions play over the shot that shows what they say; panel hung at one spot in every shot (lower pane, suction cup just under the middle sash bar, chain V to the one cup).

Light arc of the ad (one temperature pair: cool outdoor daylight, warm morning sun): cool pre-dawn, one soft source (HB1 start, B2) -> the first low sun arrives (HB1 in-shot, B3: the turn) -> warm sun behind the panel (B4) -> warm joy, rim-lit, the two of them (B5a, B6).

Moves: 3 generated moves (hook HB1, turn B3, peak B6) + edit drifts on the real-artwork stills (HA1, HB2, end card) and a small edit push on B4. B2 and B5a locked with a reason. Angle or size changes at every cut.

Route: all generated clips on **PlenxAI Seedance 2.5 (nova) 1080p**, no audio (route lock with K09). Start frames: PlenxAI Seedream 5.5 (nova) edits of the current approved frame + cast refs `refs/C1-V1.png` (Ruth), `refs/C2-V1.png` (husband).

Timing change for the caption rule (owner 2026-12-03, "caption must match the scene"): hooks now end at 2.4 s (body starts 2.4 in both arms). Arm A's card "Only one Daisy ever / slept on this windowsill." starts on Daisy's name (HA1) and finishes over the windowsill and her empty cushion (B2). Arm B's card "Daisy's spot caught the / sun again this morning." plays over the cushion's window catching the first sun (HB1, 1.4 s) and Daisy's name (HB2).

## Per shot

| Shot · time | Beat | Size + angle | Light (1.3) | Move or locked (why) | Transition in / out |
|---|---|---|---|---|---|
| HA1 · A 0.0-2.4 | Hook A: Daisy's own panel, name first | ECU -> whole panel, straight on (real artwork `designs/K11.png`) | none (real artwork) | Edit pull-back (shot list keys, compressed to 2.4 s), moving to the last frame | In: frame 1. Out: hard cut to B2 (artwork -> the real windowsill) |
| HB1 · B 0.0-1.4 | Hook B: Daisy's empty spot, the sun arrives | MS of the window head-on, cushion on the ledge, panel hung | L1 cool pre-dawn skylight -> the first low warm sun through the glass (the light is the action) | **Move 1**: slow dolly-in #027 toward the window, eased, from frame 1 (hook must move; no person in frame, hung panel far away) | In: frame 1. Out: hard cut on the scale jump MS -> ECU name |
| HB2 · B 1.4-2.4 | Hook B: the name | ECU real artwork | none | Edit push (shot list keys) | Out: hard cut to B2 |
| B2 · 2.4-9.0 | Stakes: Ruth sets Daisy's empty bowl by the cushion; her husband looks up from the table | MWS at ~40 deg to the window, eye level; window frame-left, husband soft at the table frame-right, both faces visible | L1 grief: soft cool blue-grey daylight from the window at frame-left, no sun yet, room side in shadow about 4:1, no fill | Locked #175 (stillness is the point; small hand action near the cushion) | In: hard cut. Out: hard cut MWS -> MCU (L-cut of room tone when music is licensed) |
| B3 · 9.0-14.5 | Turn: the sun comes through Daisy's suncatcher | MCU of Ruth at the ledge, ~35 deg to the glass, her hand on the cushion | L3 golden window: low morning sun from the window frame-left, warm on her face and hand, thin rim on her hair | **Move 2**: slow push-in #027 to a close-up as she lifts her eyes to the panel (realisation); the light brightens a little (overall warm, no colour patches) | In: hard cut. Out: eyeline cut (she looks up -> the panel) |
| B4 · 14.5-20.0 | Proof: the panel, chosen breed and name | CU on the hung panel, slightly low (looking up), Ruth's head soft at the lower edge | L7 product light: sun behind the panel, colours glowing; clean warm light on her hair | Locked (product hero; generators redraw a pushed panel), edit push 5% | In: eyeline. Out: hard cut CU -> MCU two-shot |
| B5a · 20.0-24.5 | Connection: her husband beside her | MCU two-shot, ~35 deg to the window, both faces three-quarter, panel above them | L4 warm joy: warm sun key from the window frame-left on both faces, soft bounce fill, warm rim on hair, about 2:1 | Locked (the arm across her shoulders is the action; a move would resize the panel above them) | In: hard cut. Out: cut on action (her hand moves toward the cushion) |
| B6 · 24.5-32.5 | Peak: they share Daisy's sunny spot | MS from behind and beside, both heads turned to each other in profile, cushion and panel in frame | L4 + backlight #098: warm sun through the window wraps both in a rim, panel glowing | **Move 3**: very slow pull-back (reverse #027) to MWS revealing window, panel, ledge and both of them. Fallback: locked clip + edit pull 8% | In: cut on action. Out: hold past the settle, hard cut to the end card (J-cut music swell 0.6 s early once the music is licensed) |
| End · 32.5-35.0 | End card (real design) | still | none | Edit push (kit) | Fade to black last 0.3 s |

Count: 3 generated moves, edit moves on 3 real-artwork stills + B4, 2 locked people shots. Cuts: 1 on action, 1 eyeline, the rest hard cuts with a size or angle change. No dissolve: K11 has no time jump or memory (the ad's one optional dissolve stays unused).

## Clip prompt rules (every clip)
Seedance 2.5 nova, 1080p, no audio, 4-9 s (long enough for the window, priced per second). Lead with the move (direction, speed, end framing) or "Locked camera, perfectly still"; one primary action; ONE beat emotion (B2 quiet grief held in, B3 surprise turning to wonder, B4 quiet awe, B5a tender comfort, B6 warm happiness together); one light sentence, overall warmth only, never coloured light on a surface; realism words "natural motion blur, shallow depth of field, visible skin texture"; product lock at the end ("remains exactly as in the first frame", same size, spot, chain V). No breath or sigh words, no grain, flare or "8k". Prompts `plenx-build/prompts/CLIP-<shot>-cine.json`, frames `FRAME-<shot>-cine.json` -> `FINAL/FF-<shot>-cine.png`.

## Per-job notes (written before each generation)
| Job | Named move (or reason for none) | Routed model | Words |
|---|---|---|---|
| FRAME-* (6) | start frames, no move | Seedream 5.5 nova (edit of approved frame + cast refs) | see the job file |
| CLIP-HB1-cine | slow dolly-in #027 toward the window | Seedance 2.5 nova 1080p 4 s | 85 |
| CLIP-B2-cine | none: locked, stakes beat (stillness) | Seedance 2.5 nova 1080p 7 s | 95 |
| CLIP-B3-cine | slow push-in #027 to CU | Seedance 2.5 nova 1080p 6 s | 88 |
| CLIP-B4-cine | none: locked product hero, edit push 5% | Seedance 2.5 nova 1080p 6 s | 81 |
| CLIP-B5a-cine | none: locked, held two-shot | Seedance 2.5 nova 1080p 5 s | 85 |
| CLIP-B6-cine | very slow pull-back (reverse #027) | Seedance 2.5 nova 1080p 9 s | 100 |
## Status 2026-12-03 (final)
- In the cuts, all cine: HB1 0.6-2.0 (generated dolly-in), B2 0.2-6.8 (locked), B3 take 2 0.3-5.8 (locked + 5% edit push; take 1's generated push ran to an ECU and panned off the panel by 2.4 s, so this move went to the edit), B4 0.2-5.7 (locked + 5% edit push), B5a 0.3-4.8 (locked, reframed ~200 px down so heads clear the TOP card), B6 0.4-8.4 (generated pull-back).
- Generated moves in the end: 2 (HB1, B6); B3's move is an edit push.
- Owner flag: Seedance reframed B3 closer and side-on, so the panel reads at a steep angle (~60 deg, past the 35 deg guide). Two takes used.
- Hook cards and the B5a card forced TOP (reasons in the recipe).
