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
