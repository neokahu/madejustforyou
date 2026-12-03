# K09 S6 cine test (2026-12-03)

One-shot test of `research/reference/cinematography-for-ai-ads-2026-12.md` on the joy peak: Grandpa laughs at the suncatcher his grandkids gave him.

## What changed from the old test (`CLIP-S6-cam-test`, H3 slow dolly-in, "warm, joyful window light")
| | Old | New |
|---|---|---|
| Light | flat, even front light; the prompt only said "warm window light" | set in the start frame: low warm late sun (about 3200K) from the window behind him at frame left, golden rim on his hair and the girl's hair, sun through the stained glass so the panel glows, soft bounce fill from the cream wall about two stops under the rim, cooler green garden outside |
| Move | slow dolly-in, about +15% face width, no parallax | push-in past a foreground edge: forward and right past the blurred fern, medium shot to medium close-up; the fern crosses the lower frame, so the room has depth |
| Action | laugh, then turn to the kids | same, one action |
| Model | MiniMax H3 768P | Kling 3.0 (`kling-3.0/video`), std 720p, no audio |

## Takes
1. `CLIP-S6-cine-t1` (prompt `CLIP-S6-cine-t1.json`): slow 20-degree arc right. Delivered about 10 degrees of drift, still read as a gentle zoom. Light, laugh, identity and panel all fine. Rejected for weak move.
2. `CLIP-S6-cine-t2` = `CLIP-S6-cine-test.mp4` (prompt `CLIP-S6-cine-test.json`): push past the fern. Kept. Same East Asian man throughout, real skin texture and rim light, panel keeps design and stays about head width, kids laugh with him, no sigh, nothing new. Flaw: from about 4.6 s the panel's left edge leaves frame, so cut by 4.5 s.

Start frame: `FINAL/FF-S6-cine.png` (GPT Image 2 image-to-image, 10 cr, prompt `KIE-GPT2-S6-cine.json`). Notes: GPT Image 2 failed three times with "Create task failed" (code 505) when given `@file:` paths, including large PNGs; it worked with `scripts/kie_upload.sh` URLs. Nano Banana Pro given `@file:` in `image_input` ignored the frame and drew an unrelated family (rejected, $0.09). Use uploaded URLs for kie image inputs.

Guard: ACK-SHOTS on both clips, reason: S6 is one shot inside an edited sequence; its cuts are made in the edit, so the two-shot recipe does not apply.

## Cuts
- **In (from S5, the name close-up, his point of view):** eyeline cut, point of view then reaction. J-cut: his laugh (or the music lift) starts 0.3 s before the picture. If S5 is dropped and S4 (unwrapping) comes straight before: cut on action, mid-slide of the paper, into his face already rising into the laugh.
- **Out (to S7):** hold 6-12 frames after the laugh peaks (about 4.0-4.5 s), then cut on his head turn toward the kids; let the laugh run 0.3-0.5 s under S7 as an L-cut. No dissolve here: the ad keeps its one dissolve for a time jump.

## Cost
$0.05 (GPT Image 2) + $0.09 (NBP, rejected) + 2 x $0.3775 (Kling 3.0) = $0.90. Logged in `marketing/facebook-ads/media-cost-ledger.csv`.

## Prompt-side realism test (2026-12-03)

Owner: "Why not include the realism technique in the video prompt instead of making your own edit?" (the edit pass was rejected as blurring the quality).

- Clip: `clips/CLIP-S6-realprompt.mp4`; side by side with the kept take: `clips/CLIP-S6-realprompt-vs-current.mp4` (left = Kling 3.0 720p kept take, right = new, first 4.5 s). Prompt `prompts/CLIP-S6-realprompt.json`.
- Model: **Seedance 2.5 (nova) on PlenxAI, 1080p native**, 75 credits ≈ $0.21. Kling 4.0 (gon, business) and Kling 4.0 Omni all answered `server_maintenance` (no charge); PlenxAI has no Kling 3.0. Seedance is the routing table's fallback for a push past a foreground. Seedance 2.5 mango only takes 15-30 s clips. The nova job sat in the queue for 60+ min (resumed with `--resume`).
- Realism words added (same move and action, 97 words): "with slight handheld drift", "Warm late sun from the window behind him at frame left backlights them and rims his hair", "Natural motion blur on moving hands, shallow depth of field, visible skin pores and texture, shot on 35mm". No grain, film stock, flare or "8k". Guard: ACK-SHOTS, reason as above (one shot in an edited sequence).
- What showed up: visible pores, wrinkles and stubble on his face at 100% (sharper than the 720p kept take, not softer); the rim light and window backlight hold; the fern crosses the lower foreground with real parallax and stays soft, the background window stays soft; a gentle float rather than a locked glide; panel keeps its design and about head-width size and stays fully in frame to 5 s; same East Asian man; kids laugh with him; nothing new; no audio, no sigh.
- What did not clearly show: motion blur on the hands (the hands move slowly, so frames stay crisp); the turn to the kids is weaker than in the Kling take (he laughs mostly toward the panel, the boy turns to him).
- Caveat: model and resolution changed along with the prompt, so the extra realism cannot all be credited to the words; 1080p native is a large part of the sharper skin.
- Verdict: prompt-side realism works on Seedance 2.5 at 1080p without losing detail; it beats the edit pass. Keep it for people shots; re-test the same words on Kling when PlenxAI's Kling is back.
