# Council transcript: grey areas in the AI video cost report (2026-11-27)

**Original ask:** "that report to see if there any other grey areas we not yet covered"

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

# Advisor responses

## contrarian

**1. The cheap stack rests on a policy workaround, and the report treats it as a footnote.** The official BytePlus Seedance route blocks realistic faces in reference images. AtlasCloud and the other resellers accept them. That is not a price risk, it is a policy gap: one enforcement sweep and the face-reference workflow dies, possibly with prepaid credit still on the account. It also breaks the rights chain. If a reseller's resale breaks its upstream terms, your commercial licence comes from a party that had no right to grant it. Nobody has read the ToS. Do that before moving the pipeline, not after.

**2. You are optimising the wrong cost.** $9.25 vs $3.30 saves about $71 per 12-ad round. Footage that is "timid", "softest" or "re-encoded at lower quality" only has to cut hook rate or raise CPA by a few percent to lose more than that in ad spend. No test measured ad performance. Every test measured whether a clip looked usable.

**3. The evidence is too thin for the claim.** One sample per shot per route, so 8/10 vs 7/10 is noise. The 35% waste figure is a hope: today's waste is 56%, and cheaper models usually push it up, not down. The 60/30/10 shot mix is a guess. Operator time spent re-rolling across three platforms is not costed at all.

**4. The fallback chain creates mismatch inside one ad.** H3 at 24 fps sits next to Mini at 60 fps with forced audio and random landscape takes, and the two models grade differently. The edit gets harder, and the shots may read as stitched together.

**5. The biggest line item is the least tested.** Stills are now most of the cost, and the stills A/B has not been reviewed.

**6. The $3.30 has an expiry date.** H3 is on a 50% promo and kie calls its pricing "beta". Show the supervisor the post-promo number, or the budget breaks in a month.

## first-principles

You're optimizing the wrong number. The business doesn't need cheap videos. It needs cheap answers: which concept and hook sells this ornament. Video generation is one input to that, and probably a small one.

Do the math the report skips. Moving from $9.25 to $3.30 saves about $6 per ad, or about $71 per 12-ad round. Each round then spends hundreds of dollars on Meta to test those 12 ads. If the cheaper routes cut thumb-stop or hold rate by even 5-10%, through the "timid camera", the softer H3 Lite output, kie's re-encoded files, Mini's 60 fps look or the landscape takes, the extra CPM waste wipes out the $71 before day two. Nobody has measured that, because "usable 8/10" is one operator's eye on one sample per shot. A take you'd accept is not the same as an ad that performs. The report has no line connecting route to CTR or ATC. Without it, the $3.30 is a precise figure for a cost that doesn't decide anything.

Second hidden assumption: the costs it leaves out don't count. The real unit cost is generation plus operator and agent hours on retries, re-prompting, format fixes (landscape, forced audio, 60 fps, 768P settings), reviewing three platforms' quirks and handling platform failures. With three resellers in a fallback chain, that work goes up, not down. One operator's time is the scarcest resource here, and the report prices it at zero.

Third: the deck now says stills are the bigger cost. So why does a 25 s ad need about 27 stills? That's a production-method question, not a pricing one, and it is the largest cost in the claim.

The right question for the supervisor is cost per validated winner, and whether switching routes changes the win rate. Test that directly. Next round, run matched pairs, the same script on the old route and on the new route, and compare hook rate on settled days. Until then, present $3.30 as the generation cost only, not the cost of an ad that works.

## expansionist

The report answers "how do we make each ad cheaper?" It never asks "what can we do now that ads are cheap?" That is the biggest gap, and it is upside, not risk.

1. **Cost per learning, not cost per ad.** At ~$3.30 instead of $9.25, the same $111 batch buys about 33 ads instead of 12. The real win is test throughput: more hook arms per concept, more concepts per round, and faster kills. The video team already builds a control cut and derives each variant by swapping only the tested segment. A hook-only swap costs maybe 3-5 s of generation, well under $1. Pitch it to the supervisor as "3x the tests for the same budget", not as "we saved $6".

2. **Stills are now the bigger cost, and they can be reused across products.** The report prices about 27 stills per ad as if every ad started from zero. A locked scene bank (cast sheets, grandma's kitchen, Christmas morning, the family sofa) can be reused across MJ4U products. Then only the product shots and the payoff shot are new. That probably halves the $1.60-2.40 stills line, and nobody has modelled it.

3. **Audience-matched variants become affordable.** Same story, different family: Nana vs Grandma, Black, Latino or Asian families, a single dad, grandparents raising kids. Personalised gifts sell on "that's MY family". Cheap generation makes this a real targeting lever instead of a luxury.

4. **Channels beyond Meta ads.** Product-page video, retargeting cuts, TikTok and Pinterest Idea Pins, email GIFs. The cost of each extra channel is now close to zero, and none of these are in the report.

5. **Video as a product feature.** A short clip showing the customer's own names on the ornament, as a post-purchase or cart-recovery preview. At a few cents per second this could lift conversion or drive an upsell. No competitor at this price point does it.

6. **Timing.** It is Black Friday week, and ornament demand peaks in the next 3-4 weeks. Volume now is worth more than fine-tuning between resellers.

## outsider

As an outsider reading this cold, the $3.30 number does not hold up. Here is what a supervisor will trip on, most important first.

1. **"Cost per video" is the wrong unit.** The business does not buy videos, it buys a test round of 12 ads that hopefully finds a winner. Last batch: $111 / 12 = $9.25. New claim: $3.30 x 12 = about $40. Show it as "$111 becomes about $40 per round." Then ask the question nobody has asked: is $70 saved per round meaningful next to the ad spend that round tests? If a round runs $500+ of Meta spend, the saving is a rounding error, and swapping to unknown resellers carries real risk. The report never puts generation cost beside media spend, so a supervisor cannot judge whether any of this matters.

2. **The 35% waste is a hope, not a measurement.** Today's waste is 56%. The cheaper routes scored 7-8/10 on one sample per shot, roughly the same keep rate as today. So where does the drop from 56% to 35% come from? Nothing given explains it. At 56% waste the figure climbs toward $4.50+. Show both numbers.

3. **Half the cost is stills, and stills were barely examined.** The doc says stills are now the bigger cost ($1.60-2.40), yet "27 stills per ad" is taken from one batch and the image A/B has not been reviewed. Asked cold: why 27 stills for one 25 s ad?

4. **Labour is missing.** Cheaper models with "timid camera," wrong aspect ratio 18% of the time, forced audio and re-encoded quality all mean more operator review and re-rolls. Operator time is the scarce resource, and it appears nowhere.

5. **Jargon.** "H3," "Mini," "kie," "768P," "keep rate" mean nothing to a supervisor. Give one plain line per route: price, quality, the catch.

6. **Promo prices are being treated as fixed.** A 50% promo plus "beta" pricing means the headline should be a range with a "promo ends" case, not one figure.

Lead with the round-level number next to ad spend, show the 56% case, and label promo prices.

## executor

Three routes, three different output formats. That will break the edit before any quality question comes up. Mini on Unifically gives 720x1280 at 60 fps and 16-25 Mbps. H3 gives 768x1344 at 24 fps and 1-4 Mbps. All of them add an audio track you can't turn off. Cutting a 60/30/10 mix into one 25 s ad means conforming every clip first. Nobody has built that step or costed its time. Fix for Monday: one normalize script in edit-kit that runs on every downloaded take. It sets 720x1280, 24 or 30 fps, no audio, a fixed CRF, and fails loudly if the clip is landscape. Then ffprobe gates the scene ledger. A clip that hasn't passed it doesn't count as usable.

Ranked by what breaks production:

1. **Silent defaults.** kie defaults to 2K. Unifically returns 18% landscape when aspect_ratio is sent in frame mode. Audio comes back even when it's turned off. Each of these is one forgotten field on one shot. Fix: a thin wrapper for each route that locks the parameters, plus an extension of the existing prompt guard so it blocks any raw call without them.

2. **The fallback chain can't be acted on yet.** "H3, then Mini, then Fast" has no trigger. What exact defect sends a shot to the next model? Who decides, and after how many retakes? Without that, the operator burns 3 to 4 H3 takes before switching, and the 35% waste figure dies. Fix: one line per defect in CRITERIA.md (timid camera, product needs to move: go straight to Mini). Cap it at two takes per route.

3. **Money stuck at a reseller.** kie charges at submit and its refund behaviour is untested. Fix: deliberately submit one invalid job this week and watch the balance. Top up in $20 steps, never in bulk.

4. **The cost figure isn't tracked.** The 60/30/10 split is a guess. Fix: tag every ledger row with model and route, then recompute $/finished-ad after the first real batch. Show the supervisor a range, not $3.30.

5. **Images.** Stills cost more than video now, and the NBP kie A/B is still unreviewed. Review it before you switch.

# Peer reviews

# Anonymization mapping (peer review)
A = Executor · B = Contrarian · C = Expansionist · D = Outsider · E = First Principles

## Review 1

**1. Strongest: B.** It's the only response that surfaces a true risk, not just a measurement gap: the realistic-face workaround sits outside BytePlus's official policy, which means both an enforcement risk (prepaid credit stranded) and a rights-chain problem (a reseller can't license what it doesn't have rights to resell). It also correctly orders everything else (thin evidence, format mismatch, promo expiry, untested stills) under that lead risk rather than treating them as equals.

**2. Biggest blind spot: C.** It answers a different question. The council was asked what's missing or wrong in the risk/grey-area analysis; C pivots entirely to upside ("more tests per dollar," new channels, timing) and never engages the ToS, rights, evidence-quality, or format-mismatch problems the other four responses raise. It's a useful pitch, but as a risk review it's non-responsive.

**3. What all five missed:** none flagged the sequencing risk of swapping core production infrastructure onto two unvetted resellers (fallback chain still untested under real load) during Black Friday week itself — the highest-stakes, least-forgiving window to discover a reseller outage, ToS enforcement, or quality regression. No response proposed a rollback plan (keep AtlasCloud warm and validated, not just "final backup") if the cheap routes fail mid-batch during peak demand.

## Review 2

1. Strongest: D. It reframes the unit of analysis correctly (cost-per-round vs Meta spend, not cost-per-video), catches the internal contradiction in the waste claim (56% today vs 35% assumed, with nothing explaining the drop), and translates the deck for its actual reader (a supervisor who doesn't know what H3/kie/768P mean). Most directly usable for the stated ask.

2. Biggest blind spot: C. It pivots to "what can we do now that ads are cheap" (reuse, audience variants, new channels) without first establishing that $3.30 is real. It never questions the 35% waste figure, the untested reseller risk, or the rights/ToS issue B raises — it builds a growth pitch on a number the other four responses show is shaky.

3. All five missed: none connect the decision to the original report's own risk table items on AI-content labeling and data/privacy. Sending real family face references to unvetted overseas resellers (kie, Unifically) for commercial ads raises both a Meta AI-disclosure exposure and a privacy question (whose faces, stored where, under whose terms) that nobody flagged, even though B gets close via rights/ToS. Also missing: a kill-rule for the migration itself — no one proposes when to abandon the cheap-stack experiment if quality or reliability fails.

## Review 3

1. Strongest: E. It is the only one that changes the decision unit to cost per validated winner and gives a test that settles it: matched pairs, same script on old vs new route, hook rate on settled days. It also folds in operator labour and the stills question. B comes a close second. Its point 1 is unique and serious: resellers accept realistic face references that the official BytePlus route blocks, so one enforcement sweep can kill the workflow and break the licence chain.

2. Biggest blind spot: C. It treats $3.30 as proven and builds "3x the tests" on it, but the 35% waste, the 60/30/10 mix and the promo prices are all unverified. It ignores quality, policy, rights and reseller risk entirely. Points 4 and 5 (new channels, personalised preview video) are off-question.

3. What all five missed is test confounding. If arms or hook swaps are generated on different routes (H3 vs Mini vs Fast), the A/B result measures the model, not the hook. Routes also differ in provenance metadata and watermarks (C2PA and similar), so Meta's "AI info" label may show on some arms and not others. That skews results, and the per-route normalize step A proposes may strip or keep that metadata unevenly. Fix: one route per test round, and labels checked per arm.

## Review 4

1. Strongest: E. It makes the point that changes the decision. Saving about $71 per round counts for nothing if weaker footage lifts CPA by a few percent, and no test measured ad performance. It also prices operator time and asks the "why 27 stills" question. Unlike B and D, it gives a concrete fix: matched pairs, same script, old route vs new route, compared on settled days. B comes a close second and is the only one to flag the face-reference policy workaround and the broken rights chain.

2. Biggest blind spot: C. It is all upside and takes the $3.30 as a given. Thin evidence, promo pricing, the 56% waste rate today, reseller and rights risk: C ignores all of it. "3x the tests" fails if the cheap footage underperforms or the platform disappears with prepaid credit.

3. What all five missed:
- **Test integrity.** The fallback chain means arms of one test can come from different models. Then the model, not the hook, may explain the result. Lock one route per test cell.
- **Generalisation.** Every result comes from 10 shots of one product. Other products, like flat prints or mugs with text, may need Fast far more than 10% of the time.
- **Meta re-encodes every upload.** The kie quality loss may vanish after Meta's compression, or get worse. Nobody compared clips after upload.
- **Peak-season throughput.** Nobody checked queue times or rate limits on the resellers during Black Friday week.

## Review 5

**1. Strongest response: B**

B surfaces the most material risks the report missed: the policy workaround (BytePlus blocks faces, resellers don't—policy sweep could kill the workflow), broken commercial licensing chain, zero ad performance testing, and ticking promo expiry. These aren't presentation fixes; they're downside risks that change the decision. E and D identify ad performance gaps, but B connects it to licensing and policy, making the case that optimizing generation cost misses the real question entirely.

**2. Biggest blind spot: C**

C assumes $3.30 is real and achievable, then pivots entirely to upside: test throughput, scene reuse, audience variants, channels. It ignores downside validation—no mention of operator time, platform dependency, ad performance testing, or promo expiry. It's bullish on a strategy that B and E raise serious doubts about. That imbalance is dangerous.

**3. What all five missed:**

- **Vendor lock-in depth:** A touches it (kie money stuck), but none explore systemic risk if kie/Unifically changes pricing, policy, or shuts down. AtlasCloud is backup but not viable as primary.
- **Meta AI label impact:** Cheaper routes will look more obviously AI-made. Meta's mandatory AI label is coming. If that triggers label-bias from audiences or Meta's algorithm, it could wipe out the $71 savings. Nobody costed it.

# Chairman verdict

## Where the Council Agrees

- **The $3.30 is a generation cost, not a business number.** Four of five advisors say it. It saves about $71 per 12-ad round ($111 down to about $40). That only matters if the cheaper footage sells as well as the old footage, and no test measured that. "Usable 8/10" is one person's eye on one take per shot.
- **The inputs are guesses.** Waste today is 56%, but the claim assumes 35% with nothing to explain the drop. The 60/30/10 shot mix is invented. H3 is on a 50% promo and kie calls its pricing "beta". At 56% waste and full prices, the figure moves well above $4.50.
- **Stills are the biggest cost and the least tested.** 27 stills per ad came from one batch, and today's kie image A/B (5 images at $0.09) has not been judged.
- **Operator time is missing.** Three resellers, each with its own quirks (2K default, 18% landscape takes, forced audio, 60 fps), mean more re-rolls and more fixes by one person.

## Where the Council Clashes

- **Risk vs upside.** The Expansionist says cheap ads mean three times the tests per round, and that volume in peak season beats fine-tuning. All five reviewers called this the biggest blind spot, because it treats $3.30 as proven. Verdict: the Expansionist is right about the goal (cost per learning, reused scene banks) and wrong about the order. Prove the number first.
- **Which risk comes first.** The Contrarian puts the policy workaround on top. First Principles puts performance on top. The Executor puts production breakage on top. Reviewers split between the Contrarian and First Principles. All three are real, and they have different owners and fixes.

## Blind Spots the Council Caught

The report's risk table already lists licence, AI labels, content filters and privacy. The gaps are what that table never resolves:
1. **The face workaround.** BytePlus officially blocks realistic face references. The resellers accept them. That is not just "content filter risk": the whole face workflow and the rights chain depend on resellers not enforcing upstream rules.
2. **Test confounding.** If arms of one test come from different models, the result measures the model, not the hook. Different routes may also carry different C2PA metadata, so Meta's AI label could show on some arms only.
3. **Mixed formats inside one ad.** 24 fps H3 next to 60 fps Mini with forced audio. No normalize step exists yet.
4. **Bad timing.** The switch is happening in Black Friday week, with no tested rollback and unknown reseller queue times under peak load.
5. **One product, one sample.** Flat prints or mugs with text may need Fast far more than 10% of the time. Nobody compared clips after Meta's own re-encode.

## The Recommendation

Adopt the cheap stack for production now, but do not present $3.30 as fact. Rank of grey areas that matter most here:

1. **Ad performance by route.** Unmeasured, and it decides whether the $71 saving is real or a loss.
2. **One route per test cell.** Without this, the 12-ad round cannot tell you which hook won. This is free to fix.
3. **The face-reference rights chain.** Read the kie and Unifically ToS this week, before more prepaid credit goes in. Top up in $20 steps.
4. **Peak-season continuity.** Keep AtlasCloud tested and funded as a live fallback, not a "final backup".
5. **Stills.** Judge the A/B, then ask why an ad needs 27 stills and whether a reusable scene bank cuts that.
6. **Format normalize plus defect triggers.** One script, two takes per route at most, a written rule for when to move to the next model.
7. **Honest numbers for the supervisor.** Show a range: per round, not per video, at 35% and 56% waste, with the post-promo price, next to the Meta spend for that round.

## The One Thing to Do First

Before the next round launches, lock each of the 12 ads to one route and pair 2-3 of them with the same script on the old Seedance Fast route. Compare hook rate and CPA on settled days. That single test tells you whether $3.30 is a real saving or an expensive one. Everything else can run alongside it.
