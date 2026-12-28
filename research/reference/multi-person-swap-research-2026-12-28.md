# Swapping several people at once in a real reaction video (research, 2026-12-28)

Question: a real phone-filmed reaction video has three people (an older woman, an adult man in a cap, a young boy). We want all three replaced by new AI-cast people, keeping their real acting, and each new person to stay the same across several edited key frames.

Today we swap ONE person: BOTSD `sd26` video edit (`person_edit` template: @image1 = source clip, @image2 = cast portrait), then Nano Banana Pro (NBP) key frames (`keyframe` template: Image 1 product, Image 2 source frame, Image 3 person, Image 4 size ref), then `sd25hd` start-to-end clips.

No paid generation was run for this note. Local evidence comes first; web claims are marked with their source and date.

## 1. What our models support

### BOTSD sd26 (Seedance video edit)
| Fact | Source |
|---|---|
| Video edit works through the BOTSD API on `sd26` (720p) only: source clip as @image1, replacement as @image2. `sd26hd` returns the source unchanged. | `~/.claude/skills/botsd/SKILL.md` (2026-12-23); PIPELINE-LESSONS 2026-12-22 |
| Cost about 19 P per 5 s; our 24 s grandma edit was 80 P (about 3.3 P per second). Inputs must be under 1.5 MB or BOTSD ignores them. | botsd skill; `scripts/pipeline/V2V-SWAP-PIPELINE.md` |
| Two different things in one pass (person + figure): "the model drops one". We always did person and figure as separate passes. | V2V-SWAP-PIPELINE.md §intro |
| At most 2 stacked passes on a clip with a visible face; skin burns and blurs after about 4 re-compressed passes. | V2V-SWAP-PIPELINE.md §3 |
| sd26 keeps the replaced subject's outline and size. | PIPELINE-LESSONS 2026-12-24 |
| BOTSD's own ref caps: sd25 family takes 10 to 50 images per job (we never tested more than 2 refs on sd26). | botsd skill model table |

Web, primary (BytePlus ModelArk docs, Seedance 2.0 and 2.5 prompt guides, read 2026-12-28):
- Editing mode: "replace the character in @video1 with @image1" is the documented pattern. Unmentioned parts stay unchanged. Write "Video 1", never "reference Video 1", or the job turns into a new-video task.
- More than 4 reference people: "stability of the model output decreases", wrong head count or duplicated people. Three people is inside the limit.
- Character-to-reference mapping goes wrong in multi-subject videos: "the first character to appear may be replaced with another referenced character". Fix from BytePlus: upload references in the order the people first appear, and bind each image to its person in the text, one line per person. Do not rely on a name written inside the image.
- Duplicate ("twin") people come from vague subject definitions and multi-view sheets. Use one single-person photo per character, and add a closing line: keep only one of each person in frame, no twins.
- Several practitioner guides (seedanceai.cc, 2026-03) still advise "edit one element at a time rather than making multiple changes in a single pass". This matches our own "drops one" note.

### Nano Banana Pro (Gemini 3 Pro Image) key frames
| Fact | Source |
|---|---|
| Up to 14 input images; "consistent resemblance for up to five individuals"; six high-fidelity shots. | Google developer blog (Nano Banana Pro launch, Nov 2025) |
| Model card limitation: "character consistency is not always perfect between input images and generated output". New capability listed: "multi character editing". | DeepMind model card, Gemini 3 Pro Image |
| First 6 images get the most weight; quality plateaus near 6 refs and can drop past 10. | aifreeapi.com (2026-02), laozhang.ai (2026-02), practitioner, not Google |
| On our jobs NBP follows the base image (Image 2, source frame) for pose and framing, and Image 1 for the product. | keyframe-swap SKILL.md, lessons A2-A4 |
| A placement edit on a two-person frame "swapped the two people's sides and aged her" (PFN-COUPLE-C0 CP-5). | PIPELINE-LESSONS 2026-12-22 |
| NBP draws a held product 1.2-1.6x too big. A small figure next to three faces is a size risk on every frame. | adapters README |
| BOTSD Nano Banana 3 ignored the person ref 4 of 4 times; only NBP on PlenxAI held person + product. | adapters README (2026-12-25) |

So NBP can take our product + source frame + 3 people refs + size ref = 6 images, exactly the high-fidelity budget. A 7th image would push one ref into the weaker slots.

### Alternatives (none tested by us)
| Tool | Multi-person | Limits | Source |
|---|---|---|---|
| Kling O1 Edit (video-to-video, Base mode keeps motion) | Up to 4 refs in total (elements + images), each element can carry a front image plus angle images | Input 3-10 s, 720p+; about $0.168/s on fal | fal.ai, Replicate, VEED pages (2025-12 to 2026-02) |
| Wan 2.2 Animate, replacement mode | Built-in masking is for one person; several people means one masked run per person | Open weights, needs GPU (RunPod) and preprocessing (pose, face, mask, background); proportions must match (boy vs adult matters) | Replicate readme (2025-09), Morphic compare page (2026-12) |
| Runway Aleph 2 / Swap | Count not stated publicly | 2-30 s, up to 1080p | Morphic compare page (2026-12), Runway news (2026-12) |
| Morphic Recast | Claims several people in one pass, one photo each | Vendor's own claim, unverified | morphic.com (2026-12) |

None of these is on our routing table. Use one only if the sd26 route fails the proof test, and record it as a new routing row.

## 2. Known failure modes for three people

1. **Swapped roles.** The new woman's face lands on the man, or the boy's ref goes to the adult. BytePlus documents this exact bug; it is worse when refs are not in first-appearance order.
2. **Identity bleed.** Features averaged between people (same eyes or jaw on two faces). Most likely between the two adults, and when people are close or overlapping. Google's model card admits consistency is not perfect.
3. **Dropped person.** One person stays as the original (sd26 "drops one" when asked for two changes), or a person vanishes.
4. **Duplicates / twins.** Same new face on two bodies. Caused by vague mapping and multi-view sheets.
5. **Kid ages up.** A boy drawn as a teen or small adult, or given an adult face on a child body. Worse when the child ref is a tight adult-style casting portrait, and when the prompt does not state the age. A face from a small crop of a group shot also drifts.
6. **Person refused.** PlenxAI NBP sometimes refuses people; a child cast portrait may be refused more often. Unknown until tried.
7. **Side swap / ageing in key frames.** Seen on PFN-COUPLE-C0 (NBP placement swapped sides and aged the woman).
8. **Face blur after stacked passes.** Three single-person sd26 passes would break our 2-pass limit.
9. **Product size drift** (unchanged from the one-person method) now compared against three heads: measure against the holder's head only.

## 3. Candidate methods, ranked

### Method 1 (recommended): one sd26 pass for all three, then key frames that take the people from that clip
This is v1 extended, not a new pipeline.
1. Three cast portraits, text only, one person per image (the `cast` template; it needs a `boy` value, which today's enum `woman|man` does not have: a template change by the one session that owns shared code).
2. One sd26 edit of the part before the product, all three people in one job: @image1 = source clip, @image2..@image4 = the three portraits **in the order each person first appears in the clip**. Bind each in text by position and look, one line each ("the older woman on the left ... from @image2; the man in the cap in the centre ... from @image3; the boy, about 8 years old, on the right ... from @image4"), plus "Keep only one of each person; no twins. The boy stays a young child of the same size." Same 【Editing Goal】 layout as `person_edit`.
3. The last frame of that clip is the person reference for every key frame: one image that already holds all three new faces in their real positions. This is what kept the grandma consistent in v1 (lessons A1).
4. Key frames: Image 1 product, Image 2 source frame, Image 3 the swapped frame (all three), Image 4 size ref; optional Images 5-6 = sharp crops of the two smaller faces from that same swapped frame if a face drifts. Stay at 6 images or fewer. Name each person by position in the prompt.

Why first: one video pass keeps every face at one compression step; the swapped frame binds identity to position, which is what NBP follows best; it reuses the approved v1 steps.
Main risk: sd26 drops or mixes one person (our "drops one" note). The proof test checks exactly this.

### Method 2 (fallback): two sd26 passes, split by person
Pass 1: the two adults (@image2, @image3). Pass 2 on the pass-1 result: the boy (@image2). Two passes is our face limit, so never three. Key frames as in Method 1. Costs about twice the video points and adds one compression step to the adults' faces. Use if Method 1 swaps or drops a person but each person swaps well on their own.

### Method 3 (last resort): no video edit, people built only in the key frames
NBP key frames with the three portraits as Images 3-5. Cheaper, but the lessons file (A1) shows faces change from frame to frame without an in-video person reference, and there is no swapped clip for the part before the product. Only if sd26 cannot hold three people at all; then also try Kling O1 Edit (4 refs, under 10 s) before this.

## 4. Proof test to run first (one cheap job)

Goal: does one sd26 pass put three new people on the right bodies, with no bleed, no drop and the boy still a child?

- **Source seconds:** a 5-6 s span from the part BEFORE the product appears where all three faces are visible at once and at least one person turns or moves (pick it from the cut sheet; it must sit inside one CUTS.json clip, no dissolve). Re-encode under 1.5 MB.
- **Refs:** three new cast portraits (PlenxAI NBP, `cast` template, one person each, clearly different from the originals; the boy's line states his age). Order them by first appearance in the chosen span.
- **Model:** BOTSD `sd26` (720p), `seconds` = span length, one job.
- **Prompt:** the `person_edit` layout with three Role-of-Target lines (one per @image, bound by position and look), "Keep only one of each person; no twins", "The boy stays a young child, same height and build as in @image1".
- **Pass criteria (owner looks):** each new face on the right body the whole span; no face shared between two people; nobody left as the original; the boy reads as the same age as the original boy; acting and timing match the source.
- **Cost:** 3 cast portraits × 4 credits = 12 PlenxAI credits (about $0.03) + one sd26 job of 5-6 s ≈ 19-22 P (about $0.35-0.40). Under $0.50 in total. If it passes, one NBP key frame from its last frame (4 credits) proves step 4.
- **If it fails:** note how (swap, bleed, drop, age), then run Method 2 on the same span (two sd26 jobs, about 40 P). Do not retake Method 1 more than once.

This test still runs through the pipeline (`pipeline.py status` first, cut and cast owner gates) and needs the `person_edit` and `cast` template changes for three people and a boy, made once by the session that owns shared code.

## Sources
Local: `.claude/skills/keyframe-swap/SKILL.md`; `research/reference/keyframe-swap-lessons-2026-12-27.md`; `research/reference/video-team/adapters/README.md`; `research/reference/PIPELINE-LESSONS.md` (2026-12-22, 2026-12-24); `scripts/pipeline/V2V-SWAP-PIPELINE.md`; `scripts/pipeline/kf_templates.json`; `~/.claude/skills/botsd/SKILL.md`; `research/reference/botsd-api.md`.

Web (read 2026-12-28):
- BytePlus, Seedance 2.0 prompt guide: https://docs.byteplus.com/docs/en/modelark/seedance-2-0-prompt-guide.md (more than 4 people, duplicated characters)
- BytePlus, Seedance 2.5 prompt guide: https://docs.byteplus.com/docs/en/modelark/seedance-2-5-prompt-guide.md (edit triggers, wrong character-to-reference mapping, order by first appearance)
- Google, Nano Banana Pro for developers: https://blog.google/technology/developers/gemini-3-pro-image-developers (5 people, 6 high-fidelity, 14 inputs)
- DeepMind, Gemini 3 Pro Image model card (consistency limits)
- fal.ai, Kling O1 video edit: https://fal.ai/models/fal-ai/kling-video/o1/video-to-video/edit (4 refs, $0.168/s); Replicate kwaivgi/kling-o1 (2026-02)
- Replicate, Wan 2.2 Animate Replace readme (2025-09): one main subject
- Morphic compare pages (2026-12-11/12): Wan Animate masking single-person; Aleph people count not stated; Recast multi-person claim (vendor)
- Morphic Seedance 2.0 guide and prompt-architects.com (2026-08): twins fix, per-character mapping
- diyai.io family portrait guide (2026-06): age drift worst in children, one reference per person
