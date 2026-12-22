# READ: PFN-COUPLE-C0 frames redo (2026-12-22)

Every doc in pipeline.py READ_DOCS read in full before any prompt. Quotes are verbatim.

## CLAUDE.md
> Check every person shot's gender, age and role against the caption pronouns
> Max 2 retakes per image or clip, then change the approach.
> No real product reference, no paid generation.
applies: the real couple figure (inputs/couple-figure-front.png, owner-approved) is the base of every figure frame; he/she in every frame match the caption pronouns (he = giver, she = receiver); max 2 retakes per frame, then change the approach; frames are shown as one sheet and nothing is clipped before the owner's go; no self-QA rounds.

## research/reference/video-team/README.md
> The main peak lands late, with the product in frame, and the ad ends on the peak or just after it.
> Its shape, artwork and printed names come from the real product.
applies: captions per §2a (<=8 words, <=2.5 w/s, >=0.5 + 0.33 s/word, 43 words in 22 s = 1.95 w/s); the peak hug CP-6 (15.5-19.5 s) holds the figure in frame; the figure is never redrawn from words, it comes from the real product image.

## research/reference/camera-and-transitions-2026-12.md
> No generated move on a held product or a hung panel that changes its apparent size; size jumps are what the owner rejected.
> If nothing changes inside the shot, keep the camera still and let the people move.
applies: 4 moving shots (CPA-1a/CPB-1a hook push, CP-4 push, CP-6 pull-back, CP-7 push), all done in the edit on locked clips because the figure or box is held; the rest locked with the people moving; one dissolve only, at the time jump into the end card.

## research/reference/cinematography-for-ai-ads-2026-12.md
> Fix the light in the start frame, not in the video prompt.
> Side light gives depth; front light flattens.
applies: every frame prompt names one off-screen motivated source and its side (L5 lamp + blue-hour window for the hand-over and opening, L6 tender close for the hook and moved beats, L4 warm joy with a rim for the peak, candlelight for the end card); angle changes on every cut.

## research/reference/seedance-prompt-method.md
> Try to specify only 1 type of camera movement in a single shot.
> Never let the model draw what we sell.
applies: (for the later clips) one move or locked per shot; in frames the figure is never written into existence from words: the real figure image is Image 1 of every frame that shows it.

## research/reference/image-to-video-prompt-method.md
> Re-describing what's already in the image is the #1 cause of warping/morphing
> Assign motion to secondary elements
applies: frame prompts refer to the figure as "the figurine from Image 1, unchanged" plus a short lock, not a fresh description; clip prompts later will only say what moves.

## research/reference/video-team/adapters/README.md
> BOTSD treats the input image as a strong reference, not a pixel-exact first frame.
> Adds wedding rings to couples.
> Draws a held product 1.2-1.6x too big
applies: held-figure size written small and anchored (a little shorter than her hand from wrist to fingertips, about half her head height); bare ring fingers stated (they are dating); frames on BOTSD gpt-image-2.5-flare 2k high (PlenxAI has no credits; Seedream with refs refused).

## research/reference/VIDEO-BUILD-GATE.md
> People must stay the same across shots: make later frames as edits of one approved frame of the same person, and pass that person's portrait refs every time.
> Seedream (any route) with reference images is refused: it ignores cast and product references (adapters README).
applies: CP-2 is made first as the people anchor (both faces, wardrobe, room); every later frame without the figure is an edit of CP-2 with the cast portraits passed; frames with the figure use the real figure as Image 1 (guard rule) and pass CP-2 and the portraits as the people references.

## research/reference/PIPELINE-LESSONS.md
> the product must be in the BASE image of an edit (Image 1), never only a side reference
> stage every product the way a real person handles it: a gift box lies flat on the table, lid open, the person looks down into it; nothing posed toward the camera
applies: the red window box lies flat on its back everywhere (her lap, her knees, the coffee table), its front flap as a cover on top; she looks down into it; the box ref passed is the EMPTY box only (never the C2 image with the old dad + dog figure); all refs are <=1280 px JPEGs listed in shotlist.json refs.

## research/reference/short-form-caption-design.md
> contrast no matter how the video behind it changes
> never over the subject's face
applies: each frame keeps its caption zone clear (top strip y 250-470 for cards 1-5, lower third y 1300-1520 for the CTA) so no face, figure, photo or box window sits under a card; the editor sets the cards on a solid box.

## research/reference/product-scale-consistency-2026-12.md
> A hand or face at a different depth is not a ruler: an object 20 % closer looks 25 % bigger.
> Show the whole holder at least from mid-chest up (medium shot) whenever the panel is held.
applies: one size card per concept first (GPT Image, cast holding the real figure at true size, medium shot from mid-chest up, 85 mm, about 2.5 m away, head and both hands in frame), owner approves it, then it is Image 1 of every held frame; size written against her face at the same depth with the word "small"; pose 2 "looking at it" (upright in both hands at lap or waist height, tilted toward her eyes); camera moves on held shots only in the edit.
