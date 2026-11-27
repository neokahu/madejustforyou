# Framed question (council, 2026-11-27)

**User's ask:** "Council that report to see if there are any other grey areas we have not yet covered."

## The business
MadeJustForYou (MJ4U): a small Shopify print-on-demand personalised-gift store (e.g. a family wooden Christmas ornament with names). The owner runs Facebook/Instagram video ads made almost entirely with AI: story-driven 20-30 s "Thai emotional film" ads showing relatives and family moments, product as payoff. One operator plus Claude agents produce them. Each product test round needs ~12 ad videos. Spend matters: a whole batch of 12 ads cost $111 last time.

## The report under review
`research/reference/video-gen-cost-alternatives-2026-11.md` (531 lines): ~20 platforms and models for AI video (Seedance 2.0 Fast/Mini, MiniMax H3, Gemini Omni, Kling, Veo, Wan, LTX...), resellers vs official APIs, subscriptions, self-hosting, method savings (keep rate, shorter clips, 480p drafts, stills), and a risk table (reliability, price drift, content filters, commercial licence, AI labels, data/privacy, payment from Vietnam, model churn). Companion test reports: `marketing/facebook-ads/MJ4U-133-C0/{H3-TEST,H3-KIE-TEST,UNIF-TEST}-2026-11-27.md`.

## What happened after the report (tests on the same 10 real ad shots)
| Route | real $/s | usable |
|---|---|---|
| Seedance 2.0 Fast, AtlasCloud (old default) | 0.156 | baseline |
| MiniMax H3, AtlasCloud | 0.080 | 8/10, timid camera |
| MiniMax H3, kie.ai | 0.040 | 7/10, output re-encoded lower quality, must set 768P (default 2K) |
| Seedance 2.0 Mini, Unifically | 0.038 | 8/10, AI faces accepted, ~18% of takes come back landscape, ornament spins in one reference shot, forced audio, 60 fps |
| H3 Lite, Unifically | 0.036 | 3/3, softest |
One sample per shot per route.

## Owner decision (2026-11-27)
- Models: H3 first -> Seedance 2.0 Mini (big camera moves, product motion) -> Seedance 2.0 Fast (last resort).
- Platforms: kie.ai -> Unifically -> AtlasCloud (final backup).
- Images: Nano Banana Pro on kie.ai ($0.09 vs $0.14). A 5-image A/B on kie is running; not yet reviewed.

## The cost claim now on the deck (slide 2)
About $3.30 per finished 20-30 s video at 35% waste (video $1.07-1.61 + stills $1.60-2.40), vs ~$9.25 today. Assumptions: 35% of takes thrown away (today it is 56%); shot mix 60% H3 / 30% Mini / 10% Fast (a guess); ~18 s of generated video used per 25 s ad and ~27 stills per ad, both from one batch; Mini and Fast are kie list prices (not yet billed on kie); stills are now the bigger cost.

## Known open items already listed
Unifically landscape bug cause; refund behaviour on failed jobs (none failed yet); Seedance Mini reference-to-video without a dangling product; reseller ToS not read; kie calls its Seedance pricing "beta" and H3 price is a 50% promo; AtlasCloud's 20% discount is open-ended.

## What is at stake
The owner is about to move the whole ad pipeline onto cheaper, less-known resellers and present the $3.30 figure to a supervisor. A wrong call means: ads that fail on quality, a platform that disappears with prepaid credit, ads rejected or accounts flagged by Meta, rights problems with AI output used commercially, or a budget built on numbers that do not hold.

## The question for the council
What grey areas, risks, unknowns or wrong assumptions does the report (and the decision and cost claim built on it) NOT yet cover, or cover too thinly? Rank what matters most for this business.
