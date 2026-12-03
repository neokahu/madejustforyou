# MadeJustForYou (MJ4U)

Shopify print-on-demand **personalized-gift** store. This repo is the research, ad production, FB-ads automation, Teeinblue asset and session-log workspace. The storefront theme is a separate repo: `~/Desktop/projects/madejustforyou-theme/shopify-theme-1/` (details in `THEME-REPO.md`). Product IDs are `MJ4U-NNN`.

## Start of every session

1. Read `_SESSION-LOGS/INDEX.md` (the `⏸ RESUME HERE` block and state table), then only the `topics/<topic>/README.md` for your task. Never load every session log.
2. Use `PROJECT-INDEX.md` as the map of where things live.
3. Run `bash scripts/verify.sh` for a green baseline before changing anything.
4. Work is split across worktrees (owner, 2026-11-30); `main` lags behind until merged. Stay inside your worktree's scope:
   - `video-ads` (branch `video-ads`, `~/Desktop/projects/worktree/madejustforyou/video-ads`): **all ad production**. That covers `marketing/facebook-ads/` (test plans, C0 builds, engine, deck), `products/*/ads/` and its media, the video-team pipeline and prompt docs, and model and platform tests (Muse, H3, Seedance).
   - `product-research` (branch `product-research`): finding and vetting products: the research flow, sprints, the product tracker, competitor pulls, product briefs.
   - `customer-support`: support tickets.
   Why: research and ad production were mixing in one worktree and its session logs.

## Hard rules

Each rule comes from a real incident; the detail is in the linked doc or session log.

- **Theme repo: code only, and `main` is the live store.** Merging or pushing to `main` in `madejustforyou-theme/shopify-theme-1` publishes to production; there is no separate publish step. Work there on `nam-dev`; merge to `main` only when the user asks. Never write notes, logs or READMEs there; they live here. The one exception is its root `CLAUDE.md`, a pointer back to this repo. Why: Shopify syncs that repo.
- **Follow the plan page.** The Phase-1 testing plan (`marketing/facebook-ads/testing-plan-page/`) decides what gets tested. Scripts are written by the screenwriter agent and reviewed per case, never by hand, and the plan is never restructured. Why: ~$5 of assets built on an off-plan restructure (2026-10-08).
- **Read the prompt doc before any image/video generation.** The PreToolUse guard (`research/scripts/generation-prompt-guard.py`) blocks prompts that break `research/reference/seedance-prompt-method.md` and `image-to-video-prompt-method.md`. Why: three failed generations in one session from ignoring the documented method (2026-09-26).
- **Generation platform order: PlenxAI first, always.** Use PlenxAI (`scripts/plenx_run.py`, skill `~/.claude/skills/plenxai`) for every image and video job; go to kie.ai only when PlenxAI does not carry the model or the job fails there, and say so. An `insufficient_credits` reply is not "out of credits": tell the owner and wait, never switch platform silently. Why: owner 2026-12-03: "Always use plenx first" after tests ran on kie.
- **Route each generation by the "Model routing by task" table** in `research/reference/video-team/adapters/README.md` (for example, product angle views come from a Seedance 2.0 Mini orbit, the default video model is H3, and big camera moves go to Mini). Don't re-test a row that has evidence; update the row when a model fails on a new job. Why: five still edits failed to turn the suncatcher panel before a Seedance test settled it (2026-11-29).
- **Research is the default, not a suggestion.** Before any generation batch, re-read the prompt method, the routing table and `05-visual-director.md`, and write per job: its named camera move (or the documented reason for none), its routed model, and its word count. When a model misbehaves, change only the one documented thing that failed and log it, never generalise a workaround to every job. ACK-<RULE> needs a one-line reason per job; a blanket ACK on a batch is not allowed. Prove a new method on one shot before a batch. Why: owner 2026-12-03, after ~30 clips came out static and emotionless because I locked every camera and ACKed the guard on every job: "what the point of the research if you go against it?"
- **Lock the product before writing frame prompts.** Per concept, one panel lock used word for word in every frame and clip prompt: real size anchored to the body ("about as wide as his head"; "two and a half palms" made it huge), a natural hold (upright on cupped palms at the chest, or tilted back toward the holder for over-the-shoulder shots; never carried flat like a tray; when walking, carried at the side in one hand by its frame edge, never pressed to the chest like a baby: owner 2026-12-03 on K21), the chain only when hung (a V from the two top corner holes to one suction cup); in held shots no chain at all, the panel shown bare (owner 2026-12-02: "remove it in images with people… the chain is a minor"; length and direction kept failing), and one exact hanging spot (which pane, how far below which bar) with the first approved hung frame passed as a position reference. Text sizes alone drift from frame to frame: pass the first approved held frame as the size reference too, and before showing a batch, compare the panel against the head across all frames side by side, not one frame at a time. Why: owner 2026-12-02 on the 5-concept PlenxAI batch: panels "weirdly big", "no one hold a panel like this", "panel position so inconsistent", "weird, uncomplete chain", then on the retakes "image size very inconsistent".
- **Never paste the real design over a panel the model drew.** The real artwork (`designs/*.png`) appears only in the name close-up and the end card. A generated panel that is off-model (wrong dog shape, lost spiral corners, washed out) is fixed generatively: an image edit of the start frame with the real design as a reference, then a new clip. Check every generated panel against its design at a 2x crop. Why: MJ4U-133 rough cuts with the render overlaid read as "a second layer of design" and three videos were wasted (2026-11-26); an agent did it again on K01 5a/5b (2026-12-03).
- **The product appears only where the story gives it a reason.** Before a frame is made, every shot with the panel must answer "why is it here, in this person's hands, now?" (being unwrapped, given, held up to look at, hung, hanging). No one stands holding it as a prop while the beat is about something else, and no shot gets the panel just to meet a "product on screen by N s" target: that target never beats story sense. Why: owner 2026-12-02 on K01 2a (Mom holding the panel while Sam walks around Maple's spot): "product should only appear where suitable… making no sense, waste of time and money".
- **QA is Claude's job, not the owner's.** Check every generated frame and clip yourself (contact sheet across the clip), retake anything that fails without asking, and bring the owner only finished results (the cut), opened on screen with `open`: video as video (one playable reel with each clip labelled, or the cut itself), never a contact sheet in place of the footage; sheets are for Claude's own checking. Never end a turn asking the owner to review clips one by one. Ask only for real decisions (story, casting, money beyond the plan). Why: owner 2026-12-03, after repeated "please review" lists: "why me to review any fucking thing, fucking open it".
- **Emotion varies with the beat; no stock sighs.** Never write breaths, sighs or "breathes out" into clip prompts (Omni Flash over-acts them into a visible sigh every shot), and never open every prompt with the same mood line. Give each shot the one emotion its story beat needs (grief only on sad beats; nervous hope, surprise, laughter, delight, warmth elsewhere). Why: owner 2026-12-03: "she sigh too much, every scene… the emotion should vary".
- **Casting matches the caption.** Check every person shot's gender, age and role against the caption pronouns; avoid hands-only hand-offs when identity matters. Why: S-C6 read as "giving the gift to some other man" (2026-10-08).
- **Gift ads show family connection.** Relatives giving the gift and happy-family memories, never the giftee alone. Why: solo shots read as lonely on MJ4U-111.
- **On-screen captions tell the storyline** in connected, complete phrases that follow the scene; never short, curt fragments. Use the caption word budget to carry the story. Each card plays over the shot that shows what it says ("he laughed" on the laugh shot, not on the close-up before it): re-time cards and shot lengths to make it so, and check every card against the picture under it before showing a cut. Why: the owner had to correct curt captions more than once (2026-11-28); on 2026-12-03 K09: "the caption not quite match the scene".
- **Captions never cover a face or the product.** Place each caption card per shot in one of two safe zones (top strip ~y 250–470 or lower third ~y 1300–1520 on 1080x1920), chosen by face/product detection across the frames it covers; never one fixed band for a whole ad, never mid-frame. Why: owner 2026-12-03 on the C0 cuts: "the caption kind of middle of the scene and cover up the characters".
- **Ad primary text uses line breaks**, authored as an array of lines in `products/<id>/ads/ad-content.json`; `engine/upload_draft.py --validate-only` enforces it.
- **Kill or scale only on settled days** (yesterday and earlier). Meta's in-day ATC and purchase counts are estimates that revise down.
- **WinningHunter: confirm the exact brand before a pull**, and query by landing domain (`searchkeyword=landingurl`), not page name. Why: fuzzy page matching pulled the wrong brand and burned credits.
- **Product tracker: one writer, two copies.** Update `products/_registry/product-tracker.csv` and re-push the Google Sheet in the same step (method in `products/_registry/README.md`).
- **Test-plan deck lives on Cloudflare only** (`marketing/facebook-ads/test-plan-deck/`, `npx wrangler@4 deploy`). Never recreate a claude.ai copy.
- **Media stays out of git.** Never `git add -f` media; back up with `scripts/backup-media.sh` (rclone to Drive) **only when the owner asks**: much media is draft and not worth saving. The pre-commit hook blocks files over 5 MB (`git config core.hooksPath .githooks`).
- **Secrets:** API keys are in `~/.global-keys.env` (check before asking for a key; never print values). `.env` files stay untracked.
- **Commits:** plain messages, no `Co-Authored-By` or Claude attribution. Another session may share this worktree: commit only your own paths.

## Definition of done

- `bash scripts/verify.sh` exits 0.
- **Ad builds:** plan page followed, guard passed (or an `ACK-<RULE>` explained to the user), casting checked against captions, media backed up.
- **Engine or kill-rule changes:** a test covers the change; if a sample verdict moves on purpose, update `EXPECTED` in `engine/tests/test_engine.py` in the same commit.
- **Anything live** (ads, deck, plan page, theme): the URL or ID is recorded in the topic README.
- **Handoff:** the `session-handoff` skill, with the `⏸ RESUME HERE` block first in `INDEX.md` and the session log (`Nothing in flight` if nothing is open).

## Where things are

| What | Where |
|---|---|
| Current state, decisions, open threads | `_SESSION-LOGS/INDEX.md` → `topics/` → `sessions/` |
| Map of the repo | `PROJECT-INDEX.md` |
| Shopify theme code (separate repo, `main` = live store) | `~/Desktop/projects/madejustforyou-theme/shopify-theme-1/` (GitHub `Minh-Quy-K/shopify-theme-1`); state in `_SESSION-LOGS/topics/shopify-theme/README.md` |
| Video ad pipeline (7-role team, `/video:new`) | `research/reference/video-team/README.md`, `.claude/agents/vt-*` |
| FB-ads engine (read-only `run.py`, dry-run-by-default `execute.py`) | `marketing/facebook-ads/engine/`, `marketing/facebook-ads/README.md` |
| Ads database (Supabase `mj4u-ads`) | `marketing/facebook-ads/db/`, `engine/db_sync.py` |
| Teeinblue mechanics, asset library | `research/reference/teeinblue-assets-guide.md`, `library/personalizer/ASSET-SYSTEM.md` |
| SOPs (Vietnamese) | separate repo `../sop-docs` |
| Verification | `scripts/verify.sh`, rules in `harness-rules.json` |
