# K01-HB (arm B, H12) · first frame + clip (+ fallback last frame) · made only after Gate B

```
BRIEF  K01-FF-HB  v1                             output: still   regime: energy
PURPOSE      Frame 1 of arm B under "Mom held it up / in Maple's sun.": the panel in Mom's hands against the
             back-door glass, still in shade, just before the sun comes through.
START STATE  [LOC-K → location: door and glass] [P-hero-crop → product] [SP1 → scale: panel vs pane/handle]
             [C1-V6 → character: hands and cuffs]
SUBJECTS     <Panel>; <Mom> (C1 label)
FRAMING      CU, eye level, from inside facing the door glass, 9:16; <Panel> ≈45 % of frame width, centred at
             30–45 % height; <Mom>'s hands at its side edges, rust cuffs at the lower corners; face out of frame
CAMERA       n/a (still)
ACTION       <Mom>'s hands press <Panel> flat against the inside of the glass, fingertips on its left and right
             frame edges, thumbs toward camera on the front of the frame; chain in a loose loop above the top edge
SECONDARY    n/a
LIGHT        the garden outside in cool shade (the sun behind a cloud, off-screen); the panel unlit, colours muted
SHOTS        n/a
MUST NOT CHANGE   ten bare fingers · rust cuffs · panel flat on the glass, facing camera
TEXT         no legible text in frame
DURATION     n/a
DRAFT/FINAL  2 takes · 2K · v1
ACCEPTANCE   reads as a shaded morning door, not night; silhouette clear; no face
```

```
BRIEF  K01-CLIP-HB  v1                           output: video   regime: energy
PURPOSE      0.00–2.40 of arm B: the sun breaks through the door glass and the panel lights softly from behind
             (onset in edit time 0.4 s, synced to the audio hit).
START STATE  [FF-HB → first frame / composition] [P-hero-crop → product] [SP1 → scale] [C1-V6 → character]
SUBJECTS     <Panel>, <Mom> (not re-described)
FRAMING      as FF-HB; end ≈6 % closer, panel ≈48 % width
CAMERA       slow push-in toward the panel, steady, easing out
ACTION       <Mom>'s hands stay still on the panel's edges. Early in the shot, direct morning sun spreads across
             the glass from its upper-left corner and comes through <Panel> from behind, so its colours brighten
             softly; warm light falls on her cuffs and fingers
SECONDARY    leaves outside the glass move slightly in the breeze
LIGHT        cool shade → direct low sun from outside, upper-left, off-screen
SHOTS        Shot 1 only
MUST NOT CHANGE   <Panel> artwork, colours and the seated dog exactly as the reference · light passes only through
             the glass and the panel, from outside · hands still, ten bare fingers
TEXT         no legible text in frame; name area soft
DURATION     generate 4 s; edit window 2.40 s; 06 sets the in-point 0.40 s before the first visible brightening
DRAFT/FINAL  3 takes · 768p · variable on retry: how early the sun arrives ("at the start of the shot")
ACCEPTANCE   the panel never looks lit by itself (E31/E43): the glass around it brightens at the same moment;
             no coloured light on a wall; colours never more saturated than P-hero; 2.40 s usable after the
             in-point
FALLBACK     if 3 takes miss the light timing: K01-FF-HB-lit = image edit of FF-HB ("sun through the glass, panel
             backlit; keep everything else unchanged"), 1 still, then a first + last frame clip (FF-HB → FF-HB-lit)
```
