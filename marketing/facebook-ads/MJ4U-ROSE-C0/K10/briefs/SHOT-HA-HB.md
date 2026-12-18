# K10 hooks · first frames + clips
Lock lines word for word (`{ROSE}` = "a ruby red"; tissue states PRODUCT-LOCK §9.1). Route: frames PlenxAI NBP 2K (Seedream 5.5 relight); clips PlenxAI Seedance 2.5 nova 1080p (BOTSD sd25hd fallback).

```
BRIEF  K10-FF-HA  v1                             output: still   regime: energy
PURPOSE      "Every Valentine's, Zoe catches her dads slow-dancing by the stove."
START STATE  [SIZE-REF-K10 → scale] [LOC-HALL → background] [C1-V6 → character Zoe's hands] [C3-V4, C4-V4 →
             characters] [P-TISSUE-K10 → product]
FRAMING      POV from the dark hallway, standing eye level, 35 mm, 9:16; the door gap at centre, under half the frame
             width; Paul and Andre slow-dancing by the stove 4 m beyond, Andre's back to camera; her two hands
             (mustard cuffs) hold the dome in tissue at her chest in the lower foreground, ~1/4 width
LIGHT        hallway dark; warm kitchen light through the gap, a warm edge on the tissue
MUST NOT CHANGE   CORE + HELD-IN-TISSUE + UNLIT + PRINT · ten bare fingers
TEXT         none
DRAFT/FINAL  2 takes · 2K · words ≈ 195
ACCEPTANCE   gap < 1/2 width; the men small but readable as two men dancing
```

```
BRIEF  K10-CLIP-HA  v1                           output: video   regime: energy
START STATE  [FF-HA → first frame]
CAMERA       Shot 1: locked camera (held dome in the foreground). Edit push-in #027 1.00 → 1.06 from frame 1 toward the gap
ACTION       beyond the gap the two men turn slowly in their sway until Andre's face comes into the warm light;
             her hands stay still
LIGHT        "The warm light through the gap holds."
SHOTS        Shot 1 only
MUST NOT CHANGE   CORE + HELD-IN-TISSUE + UNLIT + PRINT + faces stay the same; slow sway, no spins
DURATION     generate 4 s; window 2.80 s (onset 0.3 s)
DRAFT/FINAL  1 take (+1)
WORDS / ACK  ≈ 125 → ACK-LENGTH (lock 90) · ACK-OPENMOVE (held dome, push in edit)
```

```
BRIEF  K10-FF-HB  v1                             output: still   regime: energy
PURPOSE      "Zoe's dads think she never saw them dance."
START STATE  [SC-STAND-K10 → scale] [LOC-KIT] [C3-V4, C4-V4 → characters] [P-TISSUE-K10 → product]
FRAMING      MS inside the kitchen at night, eye level, 35 mm, 9:16; the dads slow-dancing by the stove left of
             centre, heads y 600-900; the dome in tissue on the counter at frame-right foreground, readable
ACTION       Andre's arms round Paul's waist, Paul's hands on Andre's shoulders, foreheads close, eyes closed
LIGHT        warm range-hood and under-cabinet light, 2:1, warm rim on both
MUST NOT CHANGE   CORE + STANDING-IN-TISSUE ("counter") + UNLIT + PRINT
DRAFT/FINAL  2 takes · 2K · words ≈ 190
```

```
BRIEF  K10-CLIP-HB  v1                           output: video   regime: energy
START STATE  [FF-HB → first frame]
CAMERA       Shot 1: slow push-in #027 toward the two men, about 8 %, easing to a stop (the dome stands)
ACTION       they turn slowly a quarter in their sway, eyes closed, faint smiles; a slow sway in place, feet
             shuffling a little, no spins, no dips
LIGHT        "The warm kitchen light holds."
SHOTS        Shot 1 only
MUST NOT CHANGE   CORE + STANDING-IN-TISSUE + UNLIT + PRINT + faces stay the same; Paul's glasses stay on
DURATION     generate 4 s; window 2.80 s (onset 0.4 s)
DRAFT/FINAL  2 takes (dance motion) · variable on retry: camera locked + edit push
WORDS / ACK  ≈ 124 → ACK-LENGTH (lock 84)
```
