# K06 reshoot fixes: H04, S5d, S5a (2026-12-05)

Job files only; nothing generated yet. G = `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K06/gatec/plenx-build`.
Frames: PlenxAI Seedream 5.5 (nova); kie GPT Image 2 file is the fallback only if PlenxAI refuses or is down (say so).
Clips: PlenxAI Seedance 2.5, server plenex (nova in maintenance), 1080p, 5 s, no audio.
Guard check (local regex run): no NEGFRAME, SEEDQUOTE, breath/sigh hits; every clip has the "remains exactly" constraint; frames under the 250-word image cap.

## Jobs

| Job | Output | --notes |
|---|---|---|
| FRAME-H04-fix.json | G/FINAL/FF-H04-fix.png | `H04 hook B frame: Mom's fingertips on Bear's collar on the brass hook, face visible, door glass empty, no panel; edit of FF-S2a-cine + C1-W2 + L1; Seedream 5.5 nova; 202 words` |
| KIE-GPT2-H04-fix.json | same | `fallback kie GPT Image 2 (PlenxAI <reason>); same prompt; 202 words` |
| CLIP-H04-fix.json | G/clips/CLIP-H04-fix.mp4 | `Locked camera (one 2.2 s hook beat, the touch is the action); Seedance 2.5 plenex 1080p (nova maintenance); 72 words; ACK-SHOTS one 2.2 s hook beat cut in the edit` |
| FRAME-S5d-fix.json | G/FINAL/FF-S5d-fix.png | `S5d peak frame recomposed to the S5c door geography so the panel hangs at the S5c spot and size, clear of their heads; FF-S5d-cine (cast/pose/light) + FF-S5c-cine (composition/position) + design; Seedream 5.5 nova; 247 words` |
| KIE-GPT2-S5d-fix.json | same | `fallback kie GPT Image 2 (PlenxAI <reason>); same prompt; 247 words` |
| CLIP-S5d-fix.json | G/clips/CLIP-S5d-fix.mp4 | `Move 3 slow pull-back reveal (reverse #027) 10-12%, panel fixed on the glass; Seedance 2.5 plenex 1080p (nova maintenance); 147 words; ACK-LENGTH fixed product lock + hung add are ~70 of the words; ACK-SHOTS one 3.9 s peak beat cut in the edit` |
| FRAME-S5a-fix.json | G/FINAL/FF-S5a-fix.png | `S5a turn frame: panel raised to his upper chest (bottom edge ~3/5 down, clear of the LOWER card), Mom draws the collar to her chest; edit of FF-S5a-cine + C1-V4 + C2-V4 + design; Seedream 5.5 nova; 239 words` |
| KIE-GPT2-S5a-fix.json | same | `fallback kie GPT Image 2 (PlenxAI <reason>); same prompt; 239 words` |
| CLIP-S5a-fix.json | G/clips/CLIP-S5a-fix.mp4 | `Locked camera (held panel: the generated push carried it down into the LOWER card; locked keeps it clear); Seedance 2.5 plenex 1080p (nova maintenance); 116 words; ACK-LENGTH fixed product lock + held add are ~45 of the words; ACK-SHOTS one 4 s turn beat cut in the edit` |

## Measurements behind the prompts

- S5c hung spot (FF-S5c-cine, in 1080x1920 units): one large door-glass pane at frame-left, x ~45-465, top bar y ~240, bottom ~1140. Panel x ~135-330 (width ~195 = 46% of the pane width, about his head width), y ~666-846: top edge ~47% of the way down the pane, centred on the pane (centre x ~232 vs pane centre ~255). Suction cup about a third down the pane.
- FF-S5d-cine: pane x ~330-765, top bar y ~300; panel x ~558-726 (39% of pane width, right of centre), y ~531-672 (too high, ~25% down the pane). In this framing the S5c spot sits behind his head and shoulders (his head x ~300-555, y ~360-700), so the exact spot cannot show without moving them. The fix recomposes S5d to the S5c geography (door glass frame-left, the couple to the right of it, the hook above his shoulder). Bonus: across the S5c->S5d dissolve the panel stays in the same place.
- FF-S5a-cine: panel y ~966-1245, hands to ~1275, width ~320 (wider than his head). Fix target: top edge just under his collar, bottom edge ~3/5 down (~y 1150), about as wide as his head; LOWER card box is y 1320-1500.

## Recipe changes (apply once the media exists; do not edit before)

- **H04 (arm B)**: `src` -> `.../plenx-build/clips/CLIP-H04-fix.mp4`, `in_s` 0.0, `out_s` 2.2, no `move` (locked). Hook B card (0.2-6.6 s): the frame keeps her face in the upper half and the lower third on cardigan and wall, so the detector should pick LOWER (the same zone that clears S2a). Add `force_zone` only if the detector flags it; if the collar buckle trips the face detector again, force LOWER with that reason.
- **S5a**: `src` -> `.../clips/CLIP-S5a-fix.mp4`, `in_s` 0.0, `out_s` 4.0; drop `speed`, `interp` and `reframe` (they were workarounds for the push that carried the panel down). Optional edit push `"move": {"zoom": [1.0, 1.04], "src": [540, 0], "out": [540, 0], "ease": "smooth"}` (top-anchored, so faces stay; panel bottom ~1150 -> ~1200, still above 1320) only if the panel stays clear of the LOWER box in every sample. Card 4: remove `force_zone` / `force_reason` once the detector reports LOWER clear.
- **S5d**: `src` -> `.../clips/CLIP-S5d-fix.mp4`, `in_s` 0.3, `out_s` 4.2, keep `dissolve_from: {"seg": "S5c", "frames": 10}` (0.4 s; S5c source plays to 4.8 s, and the clip is 5.04 s). If the pull-back fails twice: locked + edit push 6% (plan fallback).
- **H50 (arm A, free fix, no generation)**: change `move.zoom` from `[1.23, 1.28]` to `[1.28, 1.32]`, keep `src [600, 0]` / `out [540, 0]` (top-anchored, y_out = z * y_src). Measured on CLIP-H50-cine.mp4 frames at 0, 0.7, 1.4, 2.2 s: the panel's top frame bar is at source y ~1196-1204, the face from y ~160 (hair) to ~860 (chin). At 1.28 the top bar lands at y ~1531, at 1.32 at ~1590, so the LOWER box (y 1320-1500) clears it by 31 px or more for the whole 2.2 s (today, at 1.23, it sits at ~1471 and touches the box). The chin lands at ~1100-1135, above the box. Keep `force_zone: LOWER` (TOP is still his face, and the buckle still reads as a face); new `force_reason`: "TOP = his face (H50) and Mom's head (S2a); with H50 pushed 1.28->1.32 the panel's top bar sits below the LOWER box (y >= 1531)". Cost: only the panel's top ~65-75% shows (border, sky, Bear's head and shoulders), as today. If the extra 4% upscale looks soft, use `[1.28, 1.30]` (top bar >= 1531 throughout).
