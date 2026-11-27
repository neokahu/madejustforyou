Three routes, three different output formats. That will break the edit before any quality question comes up. Mini on Unifically gives 720x1280 at 60 fps and 16-25 Mbps. H3 gives 768x1344 at 24 fps and 1-4 Mbps. All of them add an audio track you can't turn off. Cutting a 60/30/10 mix into one 25 s ad means conforming every clip first. Nobody has built that step or costed its time. Fix for Monday: one normalize script in edit-kit that runs on every downloaded take. It sets 720x1280, 24 or 30 fps, no audio, a fixed CRF, and fails loudly if the clip is landscape. Then ffprobe gates the scene ledger. A clip that hasn't passed it doesn't count as usable.

Ranked by what breaks production:

1. **Silent defaults.** kie defaults to 2K. Unifically returns 18% landscape when aspect_ratio is sent in frame mode. Audio comes back even when it's turned off. Each of these is one forgotten field on one shot. Fix: a thin wrapper for each route that locks the parameters, plus an extension of the existing prompt guard so it blocks any raw call without them.

2. **The fallback chain can't be acted on yet.** "H3, then Mini, then Fast" has no trigger. What exact defect sends a shot to the next model? Who decides, and after how many retakes? Without that, the operator burns 3 to 4 H3 takes before switching, and the 35% waste figure dies. Fix: one line per defect in CRITERIA.md (timid camera, product needs to move: go straight to Mini). Cap it at two takes per route.

3. **Money stuck at a reseller.** kie charges at submit and its refund behaviour is untested. Fix: deliberately submit one invalid job this week and watch the balance. Top up in $20 steps, never in bulk.

4. **The cost figure isn't tracked.** The 60/30/10 split is a guess. Fix: tag every ledger row with model and route, then recompute $/finished-ad after the first real batch. Show the supervisor a range, not $3.30.

5. **Images.** Stills cost more than video now, and the NBP kie A/B is still unreviewed. Review it before you switch.
