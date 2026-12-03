# K09 final shot plan, arm B (35 s, 9:16)

2026-12-03. Replaces the earlier plan (edit pushes on existing clips). Rules: `research/reference/cinematography-for-ai-ads-2026-12.md` (beat table 1.2, light setups 1.3, angles 1.4, moves 1.5, transitions 1.6, realism 1.8). Captions: `script.md`, word for word. Owner said "Do it" to: relit start frames, moves only where the beat earns them, designed transitions, realism words in every prompt, all on PlenxAI.

Light arc of the ad: cool, sad, one-source (S2) -> warm key arrives with the girl (S3, S4) -> warm joy, backlit (S6-S8). One temperature pair only: warm interior key, cooler daylight outside.

Moves: 3 generated moves (hook S1B, turn S6, peak S8) + 2 edit drifts on stills (S5, end card). Everything else locked with a reason. Angles change at every cut.

Route: all generated clips on **PlenxAI Seedance 2.5 (nova) 1080p** so grade and skin match S6 (route lock). Start frames on PlenxAI Seedream 5.5 (nova) from the current approved frame + refs `refs/GR-1.png`, `GR-2.png`, kids `LI-*`, `MX-*`. kie GPT Image 2 only if Seedream cannot hold grandpa's identity (stated in the ledger).

## Per shot

| Shot · time | Beat | Size + angle | Light (1.3) | Move or locked (why) | Transition in / out |
|---|---|---|---|---|---|
| S1B · 0.0-4.3 | Hook: kids in the back seat peek at the wrapped gift | MCU two-shot, slightly low, over the front-seat headrest (soft foreground edge) | L3 golden window: low late sun through the car window camera-left, warm, high contrast | **Move 1**: slow push-through past the headrest edge #027, 10-12%, eased stop | In: frame 1. Out: hard cut on action (girl lifts the gift) |
| S2 · 4.3-7.6 | Stakes: Grandpa alone in his armchair, Duke's lead; the girl kneels beside him | MWS, slight high angle #178, room negative space; his face clearly visible | L1 grief: single soft cool daylight from a window camera-right, about 6:1, no fill | Locked #175 (stillness is the point) | In: hard cut. Out: cut on action (her knee lands) |
| S3 · 7.6-11.4 | The gift reaches him | OTS #180 over the girl's shoulder onto his face, eye level | L4 soft key 3:1 from the window camera-left, warm lamp behind (warmth arrives with her) | Locked (setup beat; held parcel) | In: cut on action. Out: eyeline cut (he looks down) |
| S4 · 11.4-14.4 | He holds the wrapped gift, hands still | Insert #185, high angle onto his hands and the parcel | Same warm key camera-left; one spec highlight on the paper edge | Locked (held product; wrap never opens) | In: eyeline. Out: cut to his POV (S5) on the paper edge |
| S5 · 14.4-21.6 | Proof: name close-up, real artwork `designs/K09.png` | POV insert on the real design | none (real artwork) | Edit pan #025 ears -> name, 6-8% over 7.2 s | In: POV cut. Out: hard cut on the caption change; **J-cut**: laugh/music lift 0.3 s early |
| S6 · 21.6-25.0 | Turn: he laughs out loud | MS -> MCU past the blurred fern | L4 warm joy, backlit by late sun, golden rim (in frame) | **Move 2**: push past the foreground fern (approved `CLIP-S6-realprompt.mp4`, 0.0-3.4 s; not regenerated) | In: J-cut. Out: hold 6-12 frames past the laugh, cut on his head turn; **L-cut** laugh 0.3 s under S7 |
| S7 · 25.0-28.9 | They hang it together | MS profile two-shot at the window, slightly low #177, his face three-quarter to camera | L7 product: sun through the panel from behind, coloured spill on hands and faces | Locked (hands on the panel; a move would resize it) | In: cut on action. Out: the ad's one **cross dissolve #044**, 0.4 s (time jump) + **J-cut** music swell 0.6 s early |
| S8 · 28.9-32.5 | Peak: he pulls both kids close, panel hung in the window behind | MWS three-shot, eye level | L4 + backlight rim #098 from the window through the hung panel | **Move 3**: slow pull-back reveal (reverse #027) 12-15%, panel fixed on the glass. Fallback: locked clip + edit push 8% if the panel drifts | In: dissolve. Out: hold 0.3 s past the settle, hard cut |
| End · 32.5-35.0 | End card (real design) | still | none | Edit push 3% | Fade to black last 0.3 s |

Count: 3 generated moves, 2 edit drifts, 4 locked. Cuts: 3 on action, 2 eyeline/POV, 1 dissolve, 1 J-cut into the laugh, 1 J-cut into the peak, 1 L-cut out of the laugh.

## Clip prompt rules (every clip)
Seedance 2.5 nova, 1080p, 5 s, no audio. Lead with the move (direction, speed, end framing) or "Locked camera, perfectly still" + the reason in the ledger; one primary action; the beat's emotion as an acting note; one light sentence (only what holds or moves); realism words: "natural motion blur, shallow depth of field, visible skin texture" (+ "slight handheld drift" on S1B only); product lock + "remains exactly as in the first frame", wrap never opens; no breath or sigh words, no grain, flare or "8k". Prompts in `plenx-build/prompts/CLIP-<shot>-cine.json`, frames `FINAL/FF-<shot>-cine.png`.
