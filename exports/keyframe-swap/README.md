# keyframe-swap

Remake a real viral gift-reaction video with our own person, our product (any size) and a new room, keeping the real
acting and timing. Key frames on PlenxAI Nano Banana Pro, animation on BOTSD Seedance 2.5. About $2.67 and 25-30 min of
generation for a 51 s video; about 8-12 min of the owner's time.

- **INSTALL.md**: how to install it and turn on the guard (start here).
- **SKILL.md**: the method Claude follows: models, look and staging rules, the 4 approval gates, the 8 steps with job
  templates, rules learnt in testing, real costs.
- **scripts/**: `v2v_cuts.py` (find the real cuts), `motion_sheet.py` (frames every 0.5 s to read the motion),
  `match_quality.py` (soften frames to the source quality), `assemble_beats.py` (fit beats, join, original audio),
  `preflight.py` (the guard that blocks rule-breaking jobs).
