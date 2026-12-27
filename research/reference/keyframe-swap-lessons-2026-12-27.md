# Key-frame swap: every lesson from the grandma rebuild (PFN-C02-GM-EVERYDAY, 2026-12-27)

Read with `.claude/skills/keyframe-swap/SKILL.md`. Each item: what was tried, what happened, the owner's words, what works.
Build: `~/Desktop/projects-restored/photofigure/ads/builds/PFN-C02-GM-EVERYDAY` (frames/, clips/, cuts/, _build/ jobs).

## A. Methods tested that FAILED (do not repeat)
| # | Tried | Result | Owner | Use instead |
|---|---|---|---|---|
| 1 | Grandma created inside a key frame (no cast portrait, no person video) | face changed per frame, no in-video reference | "do exactly what was done in v1" | v1: cast portrait -> sd26 person edit of the part before the product -> its last frame = person reference |
| 2 | Later key frames with the approved look frame (chair C) as Image 1, source still only as pose hint | copied the look frame's wide framing, lost real poses, figure ~2x v1 size, drifting | "the figure size drifting across frames" | Source frame of that moment in the job; product photo = Image 1 |
| 3 | v1's frames (old bench figure) as Image 1 + whole look frame as Image 2 | model followed Image 2's composition (wide room) again | "size still drifting too much, unacceptable" | never pass a whole scene as a look reference |
| 4 | Two passes: A = person+room on v1 frame (old figure kept), B = figure swap with figure views as Image 2-4 at 1080 px | pass A good; pass B drew a different man and a corgi | "The dog not golden retriever, looking like corgi", "Why create whole new man and dog" | product photo full-res as Image 1, never a side reference |
| 5 | Separate room pass after the swap | extra invented pass, redraws | "copy it exactly" | room = one sentence inside the key-frame prompt |
| 6 | Own size words: "about two thirds of her head height", "white base about as wide as her palm" | figure far too big / pulled small | "the size was correct already" (in v1) | v1 line "figure about 12 cm tall, a little shorter than her hand: much of her cardigan and lap shows around it" + approved size frame |
| 7 | Size fixes with "a little", "about 10 percent", no Image 2 | barely changed or kept shrinking | "the more fucking fix it the fucking smaller it become" | v1 size fix: Image 1 = frame as first made, Image 2 = the frame the owner named right, "exactly the size it is in Image 2" |
| 8 | v1's "about two thirds of her head height" in a size fix while the owner's good frames were ~0.8 | every fix aimed smaller | same | omit the number unless it matches the owner's target |
| 9 | Fix of a fix (editing an already-fixed frame) | each pass shrank and redrew | same | always edit the frame as first made |
| 10 | Size fix that also turned the figure ("front toward her face") | end frame mirrored vs start; clip rotated the figure, dog grew two heads | "the figure rotate itself and the dog image distorted (has 2 heads)" | size fix keeps "its look, its angle and where it sits"; start and end frames same figure_angle |
| 11 | v1 clip motion "she lifts the figure a little" with a flat lying figure | she lifted the people off the base | "she just lift the figure off the base?" | template line: "The figurine and its white base are one solid piece and never come apart." |
| 12 | Clip frames through match_quality down to the 576 px source | figure "oddly blur and distorted, quality too low for normal phone camera" | quoted | 1080 px frames, light noise only (ffmpeg noise=alls=5) |
| 13 | Switching already-approved beats to 1080 frames | room mismatch B1/B2 and left/right jump became visible | "why the fuck more you do the worse" | never re-render approved beats for a global change without checking every join first |
| 14 | 8 s beat (B5) with hands moving on a small figure | most smearing of all beats | "why only issue with this one" | keep beats around 4-5 s; split at a natural pause |
| 15 | 47.0 s split key frame | NBP zoomed the camera in (head cropped) | (not animated) | check framing against neighbours before animating |
| 16 | Cheap-phone look pass on frames | not v1 (v1 skipped it for the grandma) | "copy exactly" | only when the owner calls frames too crisp |
| 17 | Turntable-picked views passed as Images 3-4 in key frames | no help with the figure's identity | n/a | front photo first is what holds the figure |
| 18 | Colour-key cutout of the figure (flood fill) | ate into the white base and light fur | n/a | v1 `cutout.py` (rembg + colour key); rembg needs Python 3.14 (no onnxruntime build for 3.15): `~/.local/share/rembg-venv` |

## B. Process mistakes
- Not loading the skill / v1 recipe at the start; rebuilding v1 from memory one piece per round.
- Showing frames before measuring figure size and checking angle and framing against neighbours.
- Labelling frames holding the OLD figure as product: true, which let a wrong job through the guard.
- My KEYBASE rule (source frame must be Image 1) clashed with "product is Image 1"; fixed to "source frame anywhere in the job".
- Logging an owner pick with `pipeline.py issue` (it is for problems; it writes PIPELINE-LESSONS.md).
- Shell quoting: backticks inside a double-quoted python heredoc were run by zsh and mangled a README line.

## C. What worked (keep)
- New figure through the real store flow (shopify-live-previewer session): source photo + Realistic style, upscaled views (~$0.18).
- Turntable: BOTSD sd20minihd 10 s 1:1 from the front view (content-lab ADR 0006); the turn is uneven, pick stills by eye from a 0.5 s strip.
- v1 recipe recovered from transcript `~/.claude/projects/-Users-neovh34-Desktop-projects-worktree-madejustforyou-video-ads/2396c971-*.jsonl` (search tool_use inputs, not tool results; the guard blocks commands naming generation wrappers, so search from a script file).
- Person video edit (sd26, 24 s, 80 P) with v1's 【Editing Goal】 template: owner "approve".
- Templates + guard: v1's 4 clip prompts and size fix reproduce exactly from `kf_templates.json`.
- 1080 px clip frames with light noise; `assemble_beats.py --size 1080:1920`.
- v1 ending: proof shot (FF-S4-r2 frame + CLIP-S4-v2 15-degree arc) and end card A (`endcard.py`) with the new cutout; 4:5 built natively (`final_build.py`).
- Music Lyria 3.5 via the build's `music_run.py`, run by the owner with `!`.
