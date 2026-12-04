# K06 final shot plan, arms A and B (35 s, 9:16)

2026-12-04. K09 cine method (`K09/camera-plan.md`). Rules: `research/reference/cinematography-for-ai-ads-2026-12.md` (beat table 1.2, light setups 1.3, angles 1.4, moves 1.5, transitions 1.6, realism 1.8), `camera-and-transitions-2026-12.md`. Captions: `CAPTION-CHAIN-K06.md` (proposed set).

Look: K06 stays **cool, dim, painted back hall** (grey-blue door, cream walls), apart from K01's warm pale-wood kitchen. Cast: Mom ~65 (grey bob, cardigan), son ~35 (short brown hair, beard, rolled shirt cuffs), from the approved frames.

Light arc: cool one-source grief (hook, S2a, S2b) -> a soft warm key arrives with the gift (S3) and grows when Mom finally touches the collar with him (S5a, S5b) -> daylight through the hung panel at the peak (S5c, S5d). One temperature pair only: cool daylight from the back-door glass, warm hall lamp.

Moves: 3 generated moves (S2a stakes push, S5a turn rack-free push on Mom's face, S5d peak pull-back) + edit drifts on stills (S2b, S4, end card) and on held-panel shots (hook A, S3, S5b). Everything else locked with a reason. Angles change at every cut.

Product rules: held = bare panel, **no chain**, upright on cupped palms at the chest or tilted toward the holder, about as wide as his head; hung = one spot only: inside the door glass, centred, the V chain from the two top corner holes to one suction cup near the top of the pane; the collar stays on its brass hook to the right of the door until S5a, back on the hook from S5c.

Route: frames PlenxAI Seedream 5.5 (nova) edits of the approved frames + cast refs; clips PlenxAI Seedance 2.5 (nova) 1080p 5 s no audio (plenex if nova is down).

## Per shot

| Shot · time | Beat | Size + angle | Light (1.3) | Move or locked (why) | Transition in / out |
|---|---|---|---|---|---|
| H50 (A) · 0.0-2.2 | Hook: the son, panel in his hands, looks at the collar on its hook | MCU, eye level, 3/4 on his face, collar soft at frame edge | L1 cool: single soft daylight from the door glass camera-left, no fill | Locked camera (held panel: a move resizes it) + edit push 1.15->1.2 | In: frame 1. Out: cut on his eyeline to the hook (S2a) |
| H04 (B) · 0.0-2.2 | Hook: the back door swings shut, the collar sways on its hook | CU of the collar on the brass hook, slightly low | L1 cool from the door glass | Locked (the swing is the action); keep approved clip | In: frame 1. Out: hard cut |
| S2a · 2.2-6.6 | Stakes: earlier day, Mom's fingertips rest on the collar and stay; son behind in the kitchen doorway | MWS from behind her shoulder, profile on her face, son soft in background | L1 grief: one cool daylight from the door glass camera-right, deep shadow side | **Move 1**: slow push-in #027 from MWS to MS on her face and hand, 8-10%, eased stop (no panel in shot) | In: eyeline. Out: cut to what she sees (Bear's photo) |
| S2b · 6.6-9.4 | Stakes: Bear's photo on the fridge | Insert, eye level | photo still (existing `ST-2b.png`) | Edit push 1.0->1.08 | In: eyeline. Out: hard cut |
| S3 · 9.4-13.6 | Nervous hope: over his shoulder, the son holds the panel he chose | OTS #180 over his shoulder onto the panel, his face 3/4 | L4 soft key 3:1 from the window camera-left, warm hall lamp behind (warmth arrives with the gift) | Locked (held panel) + small top-anchored edit push 4% | In: hard cut. Out: cut to his POV: the real artwork |
| S4 · 13.6-17.4 | Proof: name close-up, real artwork `designs/K06.png` | POV insert | none | Edit pan silhouette -> name (existing canvas move) | In: POV. Out: cut on the caption change |
| S5a · 17.4-21.4 | Turn: Mom lifts the collar off the hook, son beside her holding the panel | MS two-shot, eye level, Mom 3/4 to camera | L4 warm key from camera-left, cool door glass behind as rim | **Move 2**: slow push-in #027 MS -> MCU onto Mom's face as her hand closes on the collar, 10%; panel low in frame, fixed in his hands | In: hard cut. Out: cut on action (collar comes up) |
| S5b · 21.4-25.0 | Hands: the collar held up beside the panel | Insert, slightly high | L4 warm key, one spec highlight on the brass buckle | Locked (hands + panel) + edit push 4% | In: cut on action. Out: hard cut |
| S5c · 25.0-28.6 | They hang it on the door glass; collar back on its hook beside | MS profile two-shot at the door, slightly low #177 | L7 product: daylight through the panel from behind, coloured spill on the glass and hands only | Locked (hands on the panel) | In: cut on action. Out: **cross dissolve #044 0.4 s** (small time jump) |
| S5d · 28.6-32.5 | Peak: Mom leans her head on her son's arm under the hung panel, collar on its hook | MWS two-shot, eye level, both faces clear | L7 + backlight rim #098 from the door glass through the hung panel | **Move 3**: slow pull-back reveal (reverse #027) 10-12%, panel fixed on the glass. Fallback: locked + edit push 6% | In: dissolve. Out: hard cut |
| End · 32.5-35.0 | End card (real design) | still | none | Edit push 3% | Fade last 0.3 s |

Count: 3 generated moves, 6 edit drifts/pushes, 4 locked. Cuts: 2 on action, 3 eyeline/POV, 1 dissolve, rest hard.

## Clip prompt rules (every clip)
Seedance 2.5 nova, 1080p, 5 s, no audio. Lead with the move (direction, speed, end framing) or "Locked camera, perfectly still"; one primary action; the beat's emotion as one acting note (S2a quiet longing, S3 nervous hope, S5a moved, a small brave smile, S5b tender, S5c gentle focus, S5d warm calm); one light sentence; "natural motion blur, shallow depth of field, visible skin texture"; product lock sentence + "remains exactly as in the first frame"; no breath or sigh words. Prompts `plenx-build/prompts/FRAME-<shot>-cine.json`, `CLIP-<shot>-cine.json`.
