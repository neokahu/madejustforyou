# K01 final shot plan, arm B (35 s, 9:16)

2026-12-03. Same method as the approved K09 arm B cine cut (`K09/camera-plan.md`). Rules: `research/reference/cinematography-for-ai-ads-2026-12.md` (beat table 1.2, light setups 1.3, angles 1.4, moves 1.5, transitions 1.6, realism 1.8). Captions: `plenx-recipe-35s.json`, word for word (script, story, cast, arm and shot order unchanged; arm A stays dropped).

Light arc of the ad: one warm thing in a cool room (the gold sun patch, Maple's spot) in the stakes (2a, 2b) -> warm key comes in with the hanging (3) -> golden morning, the panel backlit, warm joy (5a, 5b). The hook (HB) is the promise of that light: the panel glowing in the door glass. One temperature pair only: warm sun through the back door, cool shade in the kitchen.

Moves: 3 generated moves (hook HB, 5a, peak 5b) + 3 edit drifts (2b, 4, end card) + a small edit push on 3. 2a locked (the memory layer needs a still camera). Angles change at every cut.

Caption rule (owner 2026-12-03 on K09): every card plays over the shot that shows what it says. Mapping: hook card -> HB (her hands holding it up in the sun) · "Their boy Sam still walks around Maple's spot" -> 2a (Sam steps around the sun patch past Maple's memory) · 2b wordless (the spot itself) · "So they hung a suncatcher right above it" -> 3 (they hang it) · "Mom chose the breed and added Maple's name" -> 4 (real artwork, name) · "Next morning, Sam sat where Maple slept" -> 5a (Sam sitting on the floor, morning) · "Mom sat down beside him in Maple's sun" -> 5b (both sitting in the sun).

Route: all generated clips on **PlenxAI Seedance 2.5 (nova) 1080p**, no audio (route lock with K09). Start frames on PlenxAI Seedream 5.5 (nova) as edits of the current approved frames + cast refs `refs/C1-V2.png` (Mom), `refs/C2-V3.png` (Sam). 5 s clips, except 5b at 8 s: the peak runs 7+ s on screen and the 25 s script stretched to 32.5 s leaves no still to cover it (a 5 s clip would need 0.66x slow motion).

## Per shot

| Shot · time | Beat | Size + angle | Light (1.3) | Move or locked (why) | Transition in / out |
|---|---|---|---|---|---|
| HB · 0.0-4.0 | Hook: Mom's hands hold the panel up to the back-door glass, the sun coming through it | CU, eye level, panel against the glass; garden soft behind | L7 product light: low morning sun from the upper left outside the glass, behind the panel; kitchen side in soft shade; warm rim on her sleeves | **Move 1**: slow push-in #027 toward the panel and her hands, 8-12 %, eased, from frame 1 (hook must move). Panel held bare (no chain: held-shot rule) | In: frame 1. Out: hard cut to the wide (size jump CU -> MWS) |
| 2a · 4.0-8.6 | Stakes: Sam steps around the empty sun patch; Mom watches; Maple's B&W 70 % memory lies in the sun | MWS, eye level, facing the back door, the whole patch and both faces | L1 grief variant: the kitchen dim and cool, about 6:1, no fill; one low sun shaft through the door glass makes the gold patch the only warm, bright area; dust in the beam | Locked #175 (the memory layer is composited on a still camera; stillness is the point) | In: hard cut. Out: eyeline cut (Sam looks down at the patch -> low CU of the bowl) |
| 2b · 8.6-10.6 | The spot itself: the bowl at the patch edge, Maple's photo soft on the shelf | CU low, floor level | Same L1: warm patch round the bowl, cool dim wall and shelf | Edit push 1.00 -> 1.10 on the still, eased, toward the bowl (wordless 2 s beat) | In: eyeline. Out: hard cut (time) |
| 3 · 10.6-15.2 | Turn: they hang it together, Sam lets go, Mom presses the cup | MS two-shot at the door glass, both faces in profile / three-quarter | L4 soft warm key from the door glass in front of them, soft bounce from the cream walls, about 3:1, warm rim on hair (warmth arrives with the panel) | Locked (hands on the panel; a generated move would resize it) + small edit push 1.00 -> 1.06 | In: hard cut. Out: cut on their look up at it -> name close-up |
| 4 · 15.2-20.4 | Proof: name close-up, real artwork `designs/K01.png` | insert on the real design | none (real artwork) | Edit push in toward the name (existing 1.08 -> 1.21) | In: cut on their look. Out: the ad's one **cross dissolve #044**, 0.4 s ("Next morning", time jump) |
| 5a · 20.4-25.2 | Next morning: Sam sits on the floor in the morning sun under the hung panel, looks up at it; Mom soft at the counter | MWS, eye level | L3 golden window: low morning sun through the door glass, long warm light across the floor to Sam, panel backlit | **Move 2**: slow push-in #027 toward Sam (not the panel; the hung panel stays small in the glass), about 10 % | In: dissolve. Out: hard cut on Mom's movement toward him |
| 5b · 25.2-32.5 | Peak: Mom sits beside him in Maple's sun, mugs, they look up at the panel | MS two-shot, slightly low #177 | L4 warm joy + backlight rim #098 through the door glass, panel glowing, soft fill on faces, about 2:1, catchlights | **Move 3**: slow pull-back (reverse #027) to a wider two-shot with the panel in the door glass, 12-15 % (release). Fallback: locked clip + edit push 6 % | In: hard cut (J-cut music swell when licensed music lands). Out: hold past the settle, hard cut |
| End · 32.5-35.0 | End card (real design) | still | none | Edit push 3 % (kit) | Fade to black last 0.3 s |

Count: 3 generated moves, 3 edit drifts + 1 small edit push, 1 locked. Cuts: 1 eyeline, 1 on the look, 1 dissolve, the rest hard cuts with a size or angle change.

## Clip prompt rules (every clip)
Seedance 2.5 nova, 1080p, no audio. Lead with the move (direction, speed, end framing) or "Locked camera, perfectly still"; one primary action; the beat's one emotion (HB tender hope, 2a guarded sadness, 3 shared quiet pride, 5a peaceful warmth, 5b tender joy); one light sentence (only what holds or moves); realism words "natural motion blur, shallow depth of field, visible skin texture"; product lock last ("remains exactly as in the first frame"). No breath or sigh words, no grain, flare, "8k", no coloured light on surfaces. Prompts `plenx-build/prompts/CLIP-<shot>-cine.json`, frames `plenx-build/prompts/FRAME-<shot>-cine.json` -> `gatec/plenx-build/FINAL/FF-<shot>-cine.png`.

## Build status (2026-12-03, done)
All five generated shots are cine (PlenxAI Seedance 2.5 nova 1080p); per-job move, model and word count are in the ledger notes.
- HB: FF-HB-cine-t2 + CLIP-HB-cine. Push overshot (+53 % by 3.2 s): 0.80x + counter-zoom 1.25 -> 1.0 in the edit (~+22 % on screen).
- 2a: FF-2a-cine + CLIP-2a-cine-t2 (Sam stops short, looks, turns away) + Maple's B&W 70 % memory via `plenx-build/patch/memory_2a.py --shift 12 45 --scale 1.04 --bowl 438 1468 604 1557` (the relit frame moved the sun patch below the bowl; she now lies in it, bowl in front, Sam's foot in front of her) -> CLIP-2a-cine-t2-memory.
- 2b: ST-2b-cine, edit push. 3: FF-3-cine + CLIP-3-cine, 6 % edit push.
- 5a / 5b: the first takes redrew the small hung panel off-model. Start frames re-edited on Seedream with designs/K01.png as product reference (FF-5a-cine-panel, FF-5b-cine-panel), clips retaken (CLIP-5a-cine-t2, +19 % push over the window, no counter-zoom needed; CLIP-5b-cine-t2, 8 s pull-back, has a model-made hard cut at 0.21 s, window from 0.7 s). No flat render over any generated product (owner rule).
- Last card forced LOWER and starts at 26.5 s (TOP covers the panel; before 26.5 s LOWER touched Sam's chin).
Rejected: FF-HB-cine t1, FF-5a-cine t1, FF-5b-cine t1, CLIP-2a-cine t1, CLIP-5a-cine t1, CLIP-5b-cine t1 (panel off-model); an edit-side artwork paste was removed (reasons in the ledger).
