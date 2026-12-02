# K09 camera and transition plan (arm B, 35 s cut)

2026-12-03. Rules: `research/reference/camera-and-transitions-2026-12.md` (decision table, "Never" list). Beats and captions: `script.md`. Timeline: `plenx-build/plenx-recipe-35s.json`.

Owner direction: "Do not make camera movement dramatic for every single scene." So **3 of 9 shots move** (S1B hook, S6 laugh, S8 peak). S5 and the end card get the small edit drift a still always needs (a frozen still fails the motion gate), not a camera idea. Everything else is locked, and the people and the light carry the motion.

## Why S6 and not S4 takes the "realisation" move

In K09 the feeling turns on the laugh, not on the hands opening the paper: the caption over it is "He read it / and laughed out loud". So S6 gets the turn/realisation row (slow push-in, 10-14%), and S4 (hands sliding the paper) stays locked and hands its energy to the cut on action into the name close-up.

## Per shot

| Shot · 35 s timecode | Beat | Move or still (rule) | Named move · size | Made where · model | Transition into next shot |
|---|---|---|---|---|---|
| S1B · 0.0-4.3 | Hook (arm B: kids peek at the gift in the car) | **Move**: shot 1 must move (05-VD b2, decision table "Hook") | Dolly in #027 · 8% over the first 2.5 s, then hold | **Edit** push on the existing locked clip `K09-01-S1B` | Hard cut on action: kids lift the gift out of the car, then cut to the doorway |
| S2 · 4.3-7.6 | Stakes: Grandpa alone, Duke's lead | **Still**: "Stakes/setup = locked" | Locked-off · none | Existing clip `CLIP-S2-v3` (Omni Flash) | L-cut: music carries over; cut on the kids stepping forward |
| S3 · 7.6-11.4 | Stakes: the gift reaches him | **Still**: setup beat; drop the current 1.06-1.08 lateral reframe in `rough_k09_plenx.py` | Locked-off · none | Existing `CLIP-S3` | Eyeline cut: Grandpa looks down at the gift, cut to his hands |
| S4 · 11.4-14.4 | Turn: his hands slide the paper off | **Still**: held product, action carries it ("Action = locked"; product-scale rule 8). Drop the current 1.0-1.08 push | Locked-off · none | Existing `CLIP-S4-t2` | **Cut on action**: mid-slide of the paper, cut to the name close-up |
| S5 · 14.4-21.6 | Proof: real artwork, Boxer + "Duke" | Edit drift (existing rule c8, E40) | Slow Pan #025 from the ears down to the name · 6-8% over 7.2 s | **Edit** on the real design still, no generator | Hard cut on the caption change to "He read it / and laughed out loud" |
| S6 · 21.6-25.0 | Connection: his laugh (the emotional turn) | **Move**: turn/realisation row | Dolly in #027 · slow, eased stop; measured about 15% over 3.2 s (target was 10-14%) | **Generated**: MiniMax H3 (routing table: H3 = small push-ins), `CLIP-S6-cam-test.mp4`, use 0.0-3.4 s. Tested 2026-12-03, see below | Hard cut on action: he lifts the panel toward the window, cut to the window |
| S7 · 25.0-28.9 | They hang it together | **Still**: "Action (hanging) = locked"; the script's "slow pull back" is dropped (hands on the panel, so a generated pull-back would resize it) | Locked-off · none | Existing `CLIP-S7-v3` | Time jump to the armchair: one short **Cross dissolve #044**, 0.4 s (the ad's only dissolve, E32 allows it at a time jump); music swell starts 0.6 s before the cut (**J-cut**) |
| S8 · 28.9-32.5 | **Peak**: Grandpa pulls both kids close, panel hung behind | **Move**: peak row, the slowest move in the ad | Dolly in #027 · 8-10% over 3.6 s, eased | **Edit** push on the existing locked clip `K09-07-S8` (panel hung, not held, but an edit push keeps it exact). Mini only if the owner wants a real pull-back reveal | Hold 0.3 s past the hug's settle, then hard cut |
| S9 · 32.5-35.0 | End card | Edit drift only | Push 3% on the design | Edit | Fade to black last 0.3 s only if the music resolves there |

Count: 3 camera moves (S1B, S6, S8), 2 small drifts on stills (S5, S9), 4 locked shots (S2, S3, S4, S7). Cuts: 6 hard cuts (3 on action, 1 on an eyeline), 1 L-cut, 1 dissolve + J-cut into the peak.

## Generated vs edit, and routing

- Only S6 is a new generation. All other moves are crops on clips we already have (no cost). Edit pushes: upscale the source first, then animate the crop, because zoompan steps visibly on slow moves (research doc, "edit jitter").
- Edit push ceiling for this ad: 1.10 on S8 and S1B (S6 already carries its own move). The old 1.08 cap on every shot is replaced by "move only S1B, S6, S8".
- Route note: S6 now comes from H3 while the other people shots are Omni Flash 1.2. Check the grade and skin tone match at the S5/S6 and S6/S7 cuts; under the route lock, if they do not match, the fallback is the existing Omni Flash S6 with a 10-12% edit push.

## S6 camera test (2026-12-03)

- Prompt: `plenx-build/prompts/CLIP-S6-cam-test.json` (87 words, one move, one action, joy for the beat, no breath words, product constraint). Guard: `ACK-SHOTS` with the reason "one shot of a cut-based ad; shots are cut in the edit".
- Model: kie `minimax-h3/image-to-video`, 768P, 5 s, start frame `FINAL/FF-S6.png`. Cost: 40 credits = **$0.20**, 1 take (no second take needed). Ledger row status `test`.
- Clip: `products/suncatcher-dog-memorial/ads/MJ4U-003-C0/K09/gatec/plenx-build/clips/CLIP-S6-cam-test.mp4`.
- Checked at 2 frames/s:
  - The move reads as a calm push. Face width grows about 15% by 3.2 s and about 20% by 4.5 s. It is smooth, with no jolt or wobble. It is slightly stronger than the 10-14% target, so cut the shot at 3.4 s.
  - Grandpa stays the same East Asian man the whole time. The laugh reads as real, and he turns to the kids, who laugh with him. No sighs.
  - The panel keeps its design, stays upright and holds its size against his face: about 1.2 at the start, about 1.12 at 3.2 s, inside the 12% limit.
  - The panel's left edge touches the frame edge from about 2.5 s on. It stays readable.
  - Nothing new appears and no lettering shows.
- What this adds to the rules: on H3, a slow push on a **medium** held-product shot kept the panel's size against the face (n=1). The product-scale rule "held shots: move in the edit" still stands for close shots.
