# K04-5c (the peak) · first frame + clip · **K04 TEST SHOT** (run first, alone, before any K04 batch)

What it proves: (1) the printed pose (front carry) holds in video without merged limbs; (2) a generated arc with a lit
dome standing in the foreground keeps the dome fixed and the same size; (3) the night light setup. If it fails after
its 3 clips, 5c falls back to an embrace and card 7 to "so he pulled Nina / close, just like them." (script open item
2b, back to 04).

```
BRIEF  K04-FF-5c  v1                             output: still   regime: energy
PURPOSE      "so he carried Nina just like them."
START STATE  [LOC-BR night → background] [SC-STAND-K04 → scale] [C1-V4 → character] [C2-V4 → character]
             [P-NF-K04 → product, lit; and the printed pose to copy] [FF-5b-LIT → light continuity]
FRAMING      MWS, eye level, 35 mm, 9:16; the couple standing by the bed 2.5 m away, heads y 600-900 (wide
             headroom); the lit dome on the nightstand in the near foreground, frame-left lower, ~1/6 width, soft
ACTION       Tom stands holding Nina in a front carry: his forearms under her thighs, her legs round his waist,
             her arms round his neck, faces close, both laughing (the printed couple's pose)
LIGHT        the lamp's warm pool lights them softly from the left and below; a warm hallway rim from camera-right
MUST NOT CHANGE   CORE + STANDING ("nightstand") + LIT + PRINT · twenty fingers · his feet planted
TEXT         none legible
DRAFT/FINAL  2 takes NBP, then 1 Seedream relight pass on the keeper · 2K · words ≈ 200
ACCEPTANCE   pose reads as the print's pose at a glance; no merged limbs; dome size vs SC-STAND within 12 %
```

```
BRIEF  K04-CLIP-5c  v1                           output: video   regime: energy (peak)
START STATE  [FF-5c → first frame]
CAMERA       Shot 1: slow arc #030 of the camera 15° to the right around them, easing in and out, ending with
             both faces in three-quarter view
ACTION       Tom sways Nina slowly side to side once, laughing; Nina throws her head back laughing, then rests
             her forehead against his temple; her arms stay round his neck
LIGHT        "The lamp's warm pool and the hallway rim stay steady."
SHOTS        Shot 1 only
MUST NOT CHANGE   CORE + STANDING ("nightstand") + LIT + PRINT + faces stay the same; her legs stay round his waist
DURATION     generate 5 s; window 3.40 s
DRAFT/FINAL  up to 3 clips · variable per retry, one at a time: (1) camera locked instead of the arc, (2) "sways"
             → "holds her still, both laughing", (3) BOTSD sd25hd with the same prompt
ACCEPTANCE   arc visible; no limb merge; dome fixed in the foreground, size drift ≤ 15 % across the window
WORDS / ACK  ≈ 124 → ACK-LENGTH (lock 84)
```
