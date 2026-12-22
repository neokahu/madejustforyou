# READ: PFN-DL-C0 (docs read before plan, 2026-12-22)

## CLAUDE.md
> Never paste the real design over a panel the model drew.
> Build every concept in two stages: all first frames as images, shown to the owner as one sheet for the go
applies: the figure stays as generated (logo only composited on the plain box in S5); all frames (S1 frames 1-3, S2-S5) go to the owner as one sheet before any new clip.

## research/reference/video-team/README.md
> Words per ad: hard cap about **2.2 words per second of runtime**: 55 at 25 s, 45 at 20 s, 33 at 15 s.
> The main peak lands late, with the product in frame, and the ad ends on the peak or just after it.
applies: 27 caption words over 16.2 s (1.67 w/s); every card checked for words, speed and time on screen; end card 2.2 s with the figure in frame.

## research/reference/camera-and-transitions-2026-12.md
> **Cut on action and on eyelines.** Cut while a hand is moving (the panel being lifted, the box opened)
> No generated move on a held product or a hung panel that changes its apparent size; size jumps are what the owner rejected.
applies: S1 A/B joined by a cut on action mid-pull of the gel; held-product clips (S1, S4) generated locked, the push done in the edit.

## research/reference/cinematography-for-ai-ads-2026-12.md
> | Cut on action | cut mid-motion (paper sliding, panel lifting) | 2-4 per ad | both clips show the same action at compatible speed; 4-8 frames of motion each side |
> | Motion-matched cut | a move continues across the cut (push-in ends, next shot continues pushing; pan right into pan right) | links the hook to the second shot, or the peak | same direction and speed in both clips |
applies: clip A ends mid-pull and clip B starts on the same pull; the #027 edit push continues across the A/B cut at the same speed.

## research/reference/seedance-prompt-method.md
> Pan #025, Tilt #026, Dolly in #027 (our "slow push-in"), Zoom in #028, Tracking #029,
> Do **not** paste the spec's numbers verbatim, because Seedance treats timings as guidance only.
applies: each shot's camera named by id (#027 pushes, #029 tracking on S3, #034 handheld on S2); clip prompts describe the move in words, not spec numbers.

## research/reference/image-to-video-prompt-method.md
> | **First + last frame** | The most predictable control: give both endpoints, model interpolates.
> i2v preserves the reference image well; put product as `@image1 as first frame`
applies: S1 clip A = frame 1 -> frame 2, clip B = frame 2 -> frame 3, so the gel removal is pinned between approved stills.

## research/reference/video-team/adapters/README.md
> Draws a held product 1.2-1.6x too big, and grows small red boxes (<~18% of frame width) 1.5-2.75x.
> **Seedream 5.5 (BOTSD)** fails 3D products with a printed figure (ignores the product reference, invents couples, text, white bases) and ignores cast references: don't route those to it.
applies: check figure size against the hands on every S1 frame at 2x; no Seedream for this figure; video on BOTSD sd25hd.

## research/reference/VIDEO-BUILD-GATE.md
> "Replicate" = the reference's shot list 1:1 (CLAUDE.md). Shot list copied below with time, shot, camera move; no shot added, none dropped.
> Every join planned: no hard cut into the last scene or the end card (dissolve 0.4-0.6 s, cut on action, or match cut); one dissolve per time jump only.
applies: 5 reference shots, shot 1 split only as clips A/B of the same shot; S4 -> S5 joined by a 0.4 s dissolve.

## research/reference/PIPELINE-LESSONS.md
> PFN-FS-C0: built on the wrong reference and invented shots | Rule: replicate = the reference's shot list 1:1; brief check counts shots
> PFN-FS-C0: dead-still end card and an abrupt hard cut into the last scene | Rule: last shot is a clip with a #NNN move; join into it is a dissolve or cut-on-action
applies: S5 becomes a generated clip with a #027 move (v01 used a still with an edit push); reference confirmed as Download.mp4.

## research/reference/short-form-caption-design.md
> Readability treatments rank: **solid background box > text outline/stroke > drop shadow > font color alone.**
> Universal cross-platform safe band: **~900×1400 centered** (design text/faces/CTA inside it).
applies: white text with a black outline (no box) as v01, outline at least 2 px; each card placed in a safe zone clear of faces and the figure.

## v02 re-read (2026-12-22, new session, all ten docs read in full)
applies to v02: box refs EMPTY (PIPELINE-LESSONS couple box); gpt-image-2.5-flare for edits, no Seedream with refs (adapters README); S4 arc #030 is an owner request against the "no orbit around held product" default, so the figure is pinned to its size against the hand and the face stays out of frame; S5 end shot = lit scene with #030 orbit, logo composited on the frame before the clip (FS-C0 v07 method), joined by a 0.4 s dissolve (camera-and-transitions rule 7).
