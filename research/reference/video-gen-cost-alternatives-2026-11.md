# Video generation cost: alternatives and recommendations (2026-11)

Research date: **2026-11-27**. Research only: no sign-ups, no purchases, no paid generations.
The only account data read was our own AtlasCloud cost history, through the free read-only MCP call.

**Source tags:** **[O]** official vendor page or docs · **[R]** the reseller's own price page (official for that reseller) · **[T]** third-party article or aggregator · **[D]** derived by us from the figures cited.
Each price carries the date its source was read or published. Prices in this market change monthly.

---

## Summary

**Baseline (our ledger, confirmed again in the AtlasCloud cost API):** Seedance 2.0 Fast r2v/i2v, 720p, 9:16, audio off, on AtlasCloud, costs **$0.156 per output second**. A 5 s r2v clip on 2026-11-24 cost $0.780595. The last batch had about 491.6 billed seconds (103 clips), costing $76.69 for video, and 45 clips were used (a 43.7% keep rate). The whole batch cost $111, of which $34.31 was stills and other spend.

**One important finding first.** Our AtlasCloud Fast rate of **$7.168 per 1M tokens** (AtlasCloud page, 2026-11-27, [R]) is **1.28× the official BytePlus rate for Fast** ($5.6/M, [O], page updated 2026-10-23). We pay that premium because AtlasCloud's route accepts **realistic-face reference images**. The official BytePlus route rejects them (details in §1.2). Every "cheaper Seedance" quote below has to pass this test, or our character-reference workflow breaks.

### Top 3 recommendations

| # | Action | $/s or effect | Saving vs $0.156/s | Last batch's video ($76.69) would have cost | Batch total ($111) |
|---|---|---|---|---|---|
| 1 | **Make Seedance 2.0 Mini the default on AtlasCloud.** Same account, same API, same face-reference support; change one model ID. Keep Fast only for product close-ups. | $0.0968/s (Mini 720p, AtlasCloud, 2026-11-27 [R]) | **−38%** at equal keep rate | **$47.59** (−$29.10) | ~$81.9 |
| 2 | **Cut retake waste from 56% to ~35%** with the prompt/reference/QA practices in §5. This works at any price. | keep rate 43.7% → 65% means 0.67× the billed seconds | **−33%** | $51.4 at the Fast price | ~$85.7 |
| **1+2** | **Both together** (Mini default, keep rate 65%) | ~330 billed s × $0.0968 | **−58%** | **≈ $32.0** (−$44.7) | **≈ $66** |
| 1+2, tiered | 30% of seconds on Fast (product close-ups), 70% on Mini | blended $0.1142/s | −51% | ≈ $37.7 | ≈ $72 |
| 3 | **Add a second provider, and bake off one challenger model.** (a) PiAPI "less-restriction" Seedance lines support face references after Asset-Library review: Fast $0.106/s, Mini $0.092/s ([R], 2026-11-27). This is a backup and price lever. (b) Run a 10-shot test of **MiniMax H3**, which ranks #4 on Artificial Analysis image-to-video, just behind Seedance 2.0 at #3. It costs $0.08/s official, or $0.04/s on kie.ai. Use it for story shots without the product. | H3 via kie: $0.04/s | −74% on the shots it can take | if 70% of seconds moved to H3: ≈ $40 at today's keep rate | ~$75 |

All saving figures assume the cheaper model's keep rate equals our current Fast rate. **That is unproven for Mini and for H3.** Mini is only cheaper overall if it needs fewer than 1.61× the takes Fast needs. Run a 10–15-shot A/B (§5.1) before switching the whole pipeline.

### Short answers

- **Cheapest viable Seedance route (works with our AI-face references, no workflow change):** **AtlasCloud Seedance 2.0 Mini at $0.0968/s** (−38%).
  - PiAPI Mini (less-restriction) is $0.092/s (−41%), but each face reference must be uploaded and pass a review first.
  - Official BytePlus Mini is cheaper on paper at **$0.0756/s** (−52%), but it **blocks realistic faces in reference images**. It accepts face images only if they came from Seedream 5.0 text-to-image on the same account in the last 30 days, unedited. That rules out our Nano Banana character sheets and product composites.
- **Best alternative model:** **MiniMax H3 (Hailuo 03)**.
  - Quality: AA image-to-video Elo 1134 vs Seedance 2.0 at 1141, so it trails by 7 points ([T], read 2026-11-27).
  - Inputs: up to 9 reference images, 768p in 9:16.
  - Price: $0.08/s official ([T] citing MiniMax's price page, 2026-10-30), or $0.04/s on kie.ai ([R]).
  - Runner-up: Gemini Omni 1.2 Flash at $0.07/s ([O], 2026-11-27). It renders text legibly, but takes only 2 characters × 3 reference images, and developers report weak reference fidelity.
- **Biggest method-level saving:** **raising the keep rate** (−33% at a 65% keep rate). Our own rejects (bad hands, oversized product, duplicated people, text drift) are mostly prompt-, reference- or composition-driven, so they can be fixed before generation.
- **Blockers:**
  1. BytePlus direct: the face-reference block (above). It also needs a non-refundable $30 activation and has 3 concurrent tasks per individual account. One Trustpilot review reports a VAT/GST-ID requirement that blocked activation. Vietnam **is** on BytePlus's availability list ([O]).
  2. Volcengine is China-only, with real-name and face verification.
  3. The Sora 2 API was shut down on 2026-09-24. The Veo 3.1 previews on the Gemini API were shut down on 2026-10-22; only Google Cloud's GA Veo remains.
  4. The cheapest subscription routes (Dreamina, Higgsfield Unlimited, Lumina) are **web-only**, so Claude cannot legally script them.
  5. AtlasCloud's 20% discount is open-ended ("until we publish a change"). At list price, Fast would be $0.1935/s and Mini about $0.121/s.

---

## Comparison table (720p, 9:16 or equivalent; $ per output second)

Pixel note: Seedance 720p is 1280×720 or 720×1280. At 24 fps that is 21,600 tokens/s, so $/s = (rate per M tokens) × 0.0216 [D]. Image references are not billed on Seedance; reference **videos** are.

| Provider | Model | $/s 720p i2v | $/s 720p r2v (images) | Multi-ref | AI-face refs OK? | API | Notes | Source, date |
|---|---|---|---|---|---|---|---|---|
| **AtlasCloud (current)** | Seedance 2.0 Fast | 0.1548 | 0.1548 | ≤9 img | **Yes** ("portrait reference support") | REST + MCP | 20% promo baked in; list price $0.1935 | [R] 2026-11-27; ledger 2026-11-24 |
| AtlasCloud | **Seedance 2.0 Mini** | **0.0968** | **0.0968** | ≤9 img | Yes (same route, page advertises portrait ref support) | REST + MCP | "~2× faster than Fast"; 480p $0.045; has 720p-SR / 1080p-SR tiers (720p-SR price not published) | [R] 2026-11-27 |
| AtlasCloud | Seedance 2.0 (std) | not read | not read | ≤9 img | Yes | REST + MCP | we used it in Oct for i2v | ledger 2026-10-03 |
| AtlasCloud | Seedance 2.5 Flash | 0.109 ("from", resolution unstated) | 0.109 | ≤10 img | not checked | REST + MCP | 4–30 s; 720p price not confirmed | [R] 2026-11-27 |
| BytePlus ModelArk (official) | Seedance 2.0 Fast | 0.121 | 0.121 | ≤9 img | **No**: only trusted same-account Seedream 5.0 t2i or Seedance outputs (30 d) | REST | $5.6/M; $30 non-refundable activation; failed jobs free | [O] pricing page, updated 2026-10-23 |
| BytePlus ModelArk | **Seedance 2.0 Mini** | **0.0756** | 0.0756 | ≤9 img | **No** (as above) | REST | $3.5/M; online only, no Flex/batch discount | [O] 2026-10-23 |
| BytePlus ModelArk | Seedance 2.0 std | 0.151 | 0.151 | ≤9 img | No | REST | $7.0/M; resource pack $4.3/M (90-day expiry) | [O]; pack [T] 2026-09 |
| BytePlus ModelArk | Seedance 2.5 / 2.5 Flash | 0.231 / ~0.15 | same | ≤30 img | No | REST | 2.5 Flash API opened 2026-11-15 | [O] 2.5; Flash [T] 2026-11-13 |
| OpenRouter | Seedance 2.0 Fast / Mini | 0.121 / 0.0756 | same | yes | Presumably no (single provider "Seed" = BytePlus) | REST | plus 5.5% credit-purchase fee | [R] 2026-11-27 |
| **PiAPI** | Fast / Mini (standard line) | 0.096 / 0.084 | same | ≤12 refs | Not on standard line | REST | | [R] 2026-11-27 |
| **PiAPI** | Fast / Mini "less-restriction" | **0.106 / 0.092** | same | ≤12 refs | **Yes, after Asset-Library verification** | REST | each face asset needs a review step | [R] 2026-11-27 |
| kie.ai | Seedance 2.0 Fast | 0.124 | 0.124 | ≤9 img | Untested for faces (we used kie Seedance before without noting a block) | REST + MCP | "beta" pricing; +10% bonus on high top-ups | [R] 2026-11-27 |
| kie.ai | Seedance 2.0 Mini | **720p not published** ("from $0.012/s" is a with-video 480p rate) | — | ≤9 img | untested | REST | confirm on the pricing card before use | [R] 2026-11-27 |
| kie.ai | Seedance 2.0 std | 0.205 | 0.205 | | | | | [R] 2026-11-27 |
| fal.ai | Seedance 2.0 Fast | 0.2419 | 0.2419 | ≤9 img | Users report AI-face rejections | REST | Mini 720p $0.1547 | [R] 2026-11-27; Mini [T] |
| Replicate | Seedance 2.0 Mini | 0.09 | 0.09 | yes | not checked | REST | Fast 720p not confirmed | [T] argolink 2026-11 |
| WaveSpeed | Seedance 2.0 Fast | 0.20 (0.18 after 10% off) | same | yes | not checked | REST + MCP | "Fast Turbo" t2v $0.12 (0.108) | [R] 2026-11-27 |
| Runware | Seedance 2.0 Fast / Mini | 720p not shown (480p $0.06 / $0.036) | | yes | not checked | REST | | [R] 2026-11-27 |
| Segmind | Seedance 2.0 Fast / std | 0.121 / 0.1512 | same | yes | not checked | REST | | [R] 2026-10-13 |
| EvoLink | Seedance 2.0 Fast / std | 0.161 / 0.199 | std r2v 0.199 | yes | Says AI-generated realistic refs are supported (2.5 docs) | REST | | [R] 2026-04 / 2026-11 |
| APIMODELS | Fast / Mini, "seedance-2.0 line" | 0.153 / 0.095 | same | yes | **Yes** (real-person line) | REST | the "Dreamina line" is cheaper (0.137 / 0.048) but has **no face refs** | [R] 2026-11 |
| UnificAlly | Fast / Mini | 0.0918 / 0.038 | | | not checked | REST | far below official cost, so likely an unofficial route; reliability unknown | [R] 2026-11 |
| EachLabs, Novita, AIMLAPI, Together | Seedance 2.0 Fast | **not confirmed** | | | | | no current Fast/Mini 720p rate found | — |
| MiniMax (official) | **H3 (Hailuo 03)** 768p | 0.08 | 0.08 (first 5 images free, then $0.04 each) | ≤9 img, ≤12 refs | No published block found; test | REST | AA I2V #4; Lite $0.04, Highspeed $0.06 | [T] wireflow/teamorouter citing MiniMax page, 2026-10-30 |
| kie.ai | MiniMax H3 768p | **0.04** | 0.04 | ≤9 img | test | REST + MCP | "50% of official price" | [R] 2026-11-27 |
| Google Gemini API | Gemini Omni 1.2 Flash | ~0.07 | ~0.07 | ≤6 img (3 per character, max 2 characters) | Recognizable people blocked; minors blocked only in EEA/UK/CH | REST | 360p draft $0.023; no charge refund on safety blocks (forum) | [O] 2026-11-27 |
| Google Cloud | Veo 3.1 Fast / Lite | 0.10 / 0.05 | Fast ≤3 refs; Lite none | | | REST (Vertex) | Gemini API previews shut down 2026-10-22; Flow retires Veo 3.1 Fast on 2026-12-05; AA I2V near bottom | [T] 2026-11-14 |
| Kling (official) | Kling 3.0 std, no audio / audio | 0.084 / 0.126 | Omni: ≤7 img+elements | yes | | REST (prepaid packs) | AA I2V ~Elo 1000 (anchor) | [T] citing kling.ai/dev/pricing, 2026-10-30 |
| Kling (official) | Kling 4.0 | 0.157 | 0.157 | ≤10 img, 7 elements | | REST | launched 2026-10-15; not yet ranked | [T] argolink / fal, 2026-10 |
| Alibaba Model Studio | Wan 3.0 | 0.083 (US/EU/Tokyo) / 0.10 (SG) | same | refs supported | | REST | no open weights; AA I2V #11–12 | [O] blog; [T] rate card 2026-11-17 |
| Vidu (official) | Vidu Q3 reference / Q3-turbo | — | **0.06 / 0.05** (off-peak half: 0.03 / 0.025) | ≤7 img | | REST | Q4 preview 0.095 at 720p; Q4 ranks 20th on AA I2V | [O] platform.vidu.com/pricing 2026-11-27 |
| Runway API | Gen-4.5 / Gen-4 Turbo | 0.12 / 0.05 | Gen-4.5 has no video references | — | | REST | AA rank ~29th | [T] 2026-11 |
| Luma | Ray 3.2 | ~0.06 (5 s = $0.30) | — | — | | REST | 1080p costs 4× | [T] 2026-10 |
| Lightricks | LTX-2.5 Fast / Pro | 0.09 / 0.12 | — | — | | REST | open weights; weak on photoreal people | [T] 2026-11 |
| xAI | Grok Imagine Video 1.5 / Lite | 0.14 / ~0.03 | single image | — | | REST | Lite ~Elo 999 | [T] 2026-11 |
| OpenAI | Sora 2 | **discontinued** | — | — | — | — | API removed 2026-09-24 | [T] multiple |

---

## 1. Seedance: direct vs resellers

### 1.1 BytePlus ModelArk (official international API)

- **Rates** ([O] pricing page, updated 2026-10-23, read 2026-11-27), USD per 1M tokens, with no video input:
  - Seedance 2.0: 7.0 at 480p/720p, 7.7 at 1080p
  - **Fast: 5.6**
  - **Mini: 3.5**
  - Seedance 2.5: 10.7
  - With video input: 4.3 / 3.3 / 2.1 / 6.4 respectively
- **Token formula:** (input-video s + output s) × W × H × fps / 1024. At 720p that is $0.151 (2.0), **$0.121 (Fast)** and **$0.0756 (Mini)** per second [D]. BytePlus's own 5 s 720p examples are $0.76, $0.60 and $0.38 ([O] via [T]).
- **Free quota:** none for Seedance ([T] whizi, 2026-11-19). Only failed jobs are free, including moderation failures ([T] citing the docs).
- **Activation and limits:** you need a balance above $30, a $30+ AI Savings Plan, or a resource pack ([T] framesurfer, citing the tutorial). Packs for 2.0 cost $4.30/M (minimum 7M, i.e. $30.10), expire after 90 days and are non-refundable. Individual accounts get **3 concurrent tasks** ([T] useapi.net 2026-11-13).
- **Discount campaigns:** the 2026-08-07 → 10-07 promo (25% off Fast, 60% off Mini, enterprise pay-as-you-go only) has **ended** ([T] framesurfer). Seedance 2.x has **no offline/Flex discount**; only Seedance 1.x gets the 50% Flex rate ([T] aivideoapis).
- **Availability:** Vietnam **is listed** on "International Availability for BytePlus Model Service" ([O] docs.byteplus.com/en/docs/ModelArk/availability). The US is not.
- **Payment:** credit/debit card, PayPal for selected products, bank transfer or credit limit ([O] FAQ 2026-08-18). The per-country card table we could read does not show Vietnam, so card acceptance for VN-issued cards is **unconfirmed**. A Trustpilot reviewer ([T]) says activation required a VAT/GST ID for a business account and the $100 deposit was not refunded. Treat activation as a risk until tested with a small amount.
- **Reference-to-video:** yes, up to 9 images, 3 videos and 3 audio clips for 2.0 (all tiers).
- **The blocker: real-face policy.** "Seedance 2.5 and Seedance 2.0 series models do not support directly uploading reference images/videos that contain real human faces" ([O] portrait-asset guide). Detection does not distinguish AI-generated photoreal faces from real ones ([T] cellcog test: photoreal, painted, 3D render and Seedance's own frame were all refused on 2.5). BytePlus offers three ways around it ([O]):
  1. A preset digital-human library (10,000+ characters).
  2. **Trusted outputs**: face images from **Seedream 5.0 lite/pro/flash text-to-image**, or Seedance videos and last frames, made **on the same ModelArk account within 30 days**, **unedited**, with no cross-platform use. Compressing or forwarding the file can break the trust.
  3. Authorized real-person assets via console verification.

  Our pipeline uses Nano Banana Pro **edits** for character sheets and for product-in-hand first frames, and none of those would be trusted. Moving to BytePlus means rebuilding the still-image stage on Seedream 5.0 t2i inside ModelArk. Even then, any edited composite with a face (product placed into hands) would be rejected. **Verdict: not viable without a workflow redesign.** The saving would be 22% (Fast) or 52% (Mini).

### 1.2 Why the resellers differ: two routes

Several resellers run two lines ([R] APIMODELS):
- **"Dreamina / official international" line:** about the official price or below, and **no face references**.
- **"Real-person / portrait" line:** about 1.26–1.3× official, and **face references allowed**.

The second line explains our AtlasCloud price: Fast at $7.168/M is 1.28× $5.6/M. PiAPI's "less-restriction" lines are the same idea with an asset-review gate.

### 1.3 Volcengine (China)

Seedance 2.5 is ¥77/M tokens at 1080p, but the service requires **Chinese real-name and face verification**, which makes it effectively China-only ([T] useapi.net 2026-11-13). **Not usable.**

### 1.4 Reseller verdict for our use (r2v with AI-face refs, 720p)

| Route | $/s | vs $0.156 | Face refs | Effort |
|---|---|---|---|---|
| AtlasCloud Mini | 0.0968 | −38% | yes | change the model ID |
| PiAPI Mini, less-restriction | 0.092 | −41% | after review | new account and asset upload step |
| PiAPI Fast, less-restriction | 0.106 | −32% | after review | same |
| APIMODELS Mini, seedance-2.0 line | 0.095 | −39% | yes | new account; small, little-known vendor |
| kie.ai Fast | 0.124 | −20% | untested | we already have an integration (out of credits) |
| BytePlus Mini / Fast | 0.0756 / 0.121 | −52% / −22% | **no** | workflow redesign |
| fal / WaveSpeed / EvoLink | 0.16–0.24 | more expensive | | |

Note on **video inputs**: every route bills reference-video seconds too, at a lower per-token rate. We do not use reference videos, so the "with video" rates do not help us.

---

## 2. Alternative models

The quality benchmark is the Artificial Analysis Image-to-Video arena (v2.1, read 2026-11-27, [T]): blind votes, with Kling 3.0 Pro fixed at 1000.

| Rank | Model | Elo |
|---|---|---|
| 1 | Seedance 2.5 | 1161 |
| 2 | Utopai X | 1151 (no API) |
| 3 | **Seedance 2.0** | 1141 |
| 4 | **MiniMax H3 768p** | 1134 |
| 5 | SkyReels V4 | 1125 |
| 9 | MiniMax H3 Max | ~1116 |
| ~11 | Wan 3.0 | 1109 |
| 14 | Gemini Omni 1.2 Flash | 1085 |
| 20 | Vidu Q4 Preview | 1032 |
| 22–24 | Kling 3.0 Omni / 3.0 Pro | 1004 / 1000 |
| 28–29 | Veo 3.1 Fast / Lite | 935 / 931 |

Seedance 2.0 Fast and Mini are not ranked separately. Kling 4.0 is not ranked yet.

### 2.1 MiniMax H3 (Hailuo 03), the best alternative

- **Price:** $0.08/s at 768p, $0.13 at 2K. The rate is the same for t2v, i2v and r2v. The first 5 input images are free, then $0.04 each ([T] citing MiniMax pricing, 2026-10-30). **kie.ai: $0.04/s at 768p** ("50% of official", [R] 2026-11-27). Cheaper tiers: H3-Lite $0.04, Highspeed $0.06 (official).
- **Capability:** text, first/last frame, and reference-to-video with 1–9 images (12 multimodal refs total), 4–15 s, 9:16, native audio. Failed and moderated tasks are refunded on EvoLink ([R]); MiniMax does not charge for failed moderation ([T] hiapi).
- **Quality:** only 7 Elo behind Seedance 2.0 on I2V, and #1 on LMArena image-to-video (per [T] leadwave).
- **Hands and people:** reviewers still list hand and identity drift as limitations. It is not deterministic.
- **Face policy:** we found **no published restriction** on realistic face references, but did not verify it. Test before committing.
- **Risk:** 768p is slightly above 720p (fine). Kie's H3 pricing is a reseller promo and could change.

### 2.2 Gemini Omni 1.2 Flash (Google)

- **Price:** $12/M output tokens × 5,792 tokens/s, about **$0.07/s at 720p**. 360p drafts cost $0.023/s, 1080p (upsampled) $0.104/s ([O] ai.google.dev pricing, 2026-11-27). Paid tier only, and paid-tier data is not used for training ([O]).
- **References:** up to **6 images, at most 3 per character and 2 characters** ([O] aistudio docs). This limits our family scenes, which often have 3+ people. The API docs list first/last-frame interpolation (3–10 s).
- **Strength:** legible on-screen text "spelled as written" ([R] Segmind). That may help ornament names.
- **Weaknesses:**
  - Developer forum (1.1, [T]): references are "heavily redesigned", there was no true first-frame input, and credits are consumed on safety refusals.
  - The docs say uploads of "certain recognizable people" are blocked, and minors are blocked only in EEA/UK/CH.
  - AA I2V is 14th, with an Elo 56 below Seedance 2.0.
- **Verdict:** worth one test for **product-text close-ups**. Not a default.

### 2.3 Kling 3.x / 4.0

- **Kling 3.0 (official):** $0.084/s at 720p without audio, $0.126 with audio ([T] citing kling.ai/dev/pricing, 2026-10-30). The official API is sold in **prepaid unit packs**; one source cites a $500 commitment for that rate ([T] morphed).
- **Kling 3.0 Omni (O3):** up to 7 reference images plus elements. Resellers charge $0.0756/s at 720p without audio ([R] UnificAlly).
- **Kling 4.0 (2026-10-15):** $0.157/s at 720p and $0.235 at 1080p; reference images add no cost; up to 10 images, 5 videos and 7 elements ([T] argolink / fal, 2026-10). kie.ai charges $0.1425 at 720p.
- **Quality:** Kling 3.0 is the AA anchor at ~1000, about 140 Elo below Seedance 2.0.
- **Verdict:** Kling 3.0 is cheap but clearly weaker on I2V. Kling 4.0 costs as much as our current rate and is unranked. **No saving.**

### 2.4 Google Veo 3.1 Fast / Lite

- **Price:** Fast $0.10/s at 720p with audio (1080p $0.12); Lite $0.05/s with **no reference images**. These are on Google Cloud (Gemini Enterprise Agent Platform) ([T] whizi 2026-11-14, citing Google pages).
- **Status:** the Gemini API previews were **shut down 2026-10-22** ([T], several sources quoting the Gemini deprecations page). Flow retires Veo 3.1 Fast and Quality on 2026-12-05.
- **Quality:** AA I2V rank 28–29.
- **Verdict:** **drop.**

### 2.5 OpenAI Sora 2

API removed **2026-09-24** with no replacement ([T] teamday, fluxnote, kompozy). **Not an option.**

### 2.6 Wan

- **Wan 3.0 (API only, no weights):**
  - Price: $0.10/s at 720p in Singapore; about **$0.083** in the US/Frankfurt/Tokyo/HK regions ([O] Model Studio blog; [T] wireflow rate card 2026-11-17). A "limited-time 30% off" was shown; a 30 s free quota exists in Singapore (90 days).
  - Capability: 2–30 s clips with reference-to-video.
  - Quality: AA **T2V #1**, but I2V only ~#11–12.
- **Wan 2.2 (open, Apache-2.0):** about 720p. Hosted: fal ~$0.08/s; RunPod endpoint $0.30 per 5 s ([T] runpod 2026-10).
- **Verdict:** Wan 3.0 is a possible test (−47% on US regions). For people and hands from a first frame it ranks well below Seedance and H3.

### 2.7 LTX-2 / LTX-2.5 (Lightricks)

- **Price:** Fast $0.09/s and Pro $0.12/s at 720p on the official API ([T] hokai citing LTX docs).
- **Licence:** open weights under the community licence, free under $10M revenue.
- **Verdict:** positioned on speed and cost, not photoreal people ([T]). **Not for our people/hands shots.**

### 2.8 Vidu

- **Price** ([O] platform.vidu.com/pricing, read 2026-11-27): Q3 reference-to-video at 720p is **$0.06/s (viduq3)** and **$0.05 (q3-turbo)**; q3-mix/drama/ad cost $0.10. **Off-peak is half price** for q3 and q3-turbo ($0.03 / $0.025). Q4 preview costs $0.095 at 720p. Q2 reference-to-video costs $0.23 per 5 s at 720p.
- **References:** up to 7.
- **Quality:** Q3 Pro ranks in the low 20s on AA; Q4 preview is #20.
- **Verdict:** the cheapest multi-reference API, especially with off-peak scheduling, which batch jobs from Vietnam could use. **Quality is the question.** Worth a cheap 5-shot test for wide story shots only.

### 2.9 Runway, Luma, Pika

- **Runway:** Gen-4.5 $0.12/s and Gen-4 Turbo $0.05/s on the API (credits at $0.01); Gen-4.5 has no video references ([T]). AA rank ~29.
- **Luma Ray 3.2:** about $0.06/s at 720p (5 s = $0.30); 1080p costs 4× ([T] hiapi 2026-10).
- **Pika:** Pika 2.5 about $0.04/s; "Pika H3 Flex" from $0.01/s ([T]).
- **Verdict:** none fits realistic-people r2v at our quality bar.

### 2.10 Newcomers in 2026 worth knowing

- **Seedance 2.0 Mini** (2026-06-15). The single most relevant change.
- **Seedance 2.5 / 2.5 Flash.** 2.5 Flash costs about $0.15/s at 720p officially.
- **MiniMax H3** (2026-07-31).
- **Wan 3.0** (2026-08).
- **Gemini Omni 1.2 Flash** (GA 2026-11-05).
- **Kling 4.0** (2026-10-15).
- **Vidu Q4 preview.**
- **HappyHorse 1.x** (Alibaba): AA I2V ~1022–1036.
- **Grok Imagine Video 1.5 Lite:** ~$0.03/s, Elo 999.
- **SkyReels V4:** AA I2V #5, $21/min ≈ $0.35/s.
- **HeyGen Video 1:** #6, $2.40/min = $0.04/s. Built on H3.
- **Utopai X:** #2, but no API.

---

## 3. Subscriptions, unlimited and credit packs

Our volume is about 100–150 clips × 4–6 s per batch, 2–4 batches a month. That is roughly **500–700 s per batch, about 1,000–2,800 s per month**. At our current rate that costs about $156–437 a month.

| Plan | Effective $/s (720p) | Covers our volume? | Scriptable legally? | Notes (source, date) |
|---|---|---|---|---|
| **Dreamina** (ByteDance official app) | Credits/s at 720p: Seedance 2.0 = 17, Fast = 8, Mini = 5. At renewal prices: Basic $15 / 1,575 cr, Standard $36 / 3,885, Advanced $79 / 8,645, so about **$0.073/s Fast** and **$0.046/s Mini** [D]. The US-only $0.29 first month gives $0.0009–0.0031/s. | Advanced covers ~1,080 s of Fast or ~1,730 s of Mini | **No public API.** Web only. useapi.net sells an unofficial API layer over consumer accounts, which risks a ToS breach and account ban. | [O] dreamina.capcut.com; plan prices [T] whizi/wavespeed 2026-11-21. Regional price for VN not confirmed; face-reference policy likely the same as BytePlus; a paid-output watermark is reported ([T]). |
| **BytePlus Lumina** (BytePlus's web app) | "Up to 86% off" Mini for Advanced/Ultra and annual members (limited time) | unknown | Web only | [R] ai.byteplus.com/lumina, 2026-11 |
| **Higgsfield Seedance Unlimited** | add-on: $35 for 1 day, $170 for 7 days, $299 for 14 days; "Enhanced Seedance 2.0 Fast", 480/720p | 1 concurrent job at about 5 min each, so ~12/hour | **No.** "Not accessible via MCP, CLI, Canvas"; web only | [R] higgsfield blog, 2026-06/07. Whether it is still on sale in Nov 2026 is **unconfirmed**. |
| Hailuo app (MiniMax) | Yearly/Pro/Max plans work out to about $0.047–0.059/s for H3 at 768P. **Max ($216/mo) adds unlimited Hailuo 2.0/2.3** (not H3) in a slow queue. | yes for H3 credits | Web app; the MiniMax API is separate and pay-as-you-go | [T] zemith 2026-11-14 |
| Magnific (formerly Freepik) Premium+ | "Unlimited" only on selected older models (e.g. Kling 2.5) | n/a | Web | [T] 2026-11 |
| Krea Pro / Max | $35 or $135 a month in compute units; ~65 Seedance 2.5 clips on Pro | no | Web | [T] 2026-11 |
| Runway plans | Seedance 2.0 Fast is ~232 credits per 8 s on the web; legacy Explore mode moves to Max on 2026-11-30 | no | the Runway API is separate and per credit | [T] useapi.net / higgsfield |
| OpenArt / Kling web / Vidu web | credit plans; Vidu free tier is non-commercial | | web; OpenArt has MCP on its plans | [T] |

**Verdict:**
- Only Dreamina would beat pay-as-you-go at our volume, by about 50–55% vs AtlasCloud Mini.
- But it is web-only, gives **no legal scripting path**, and likely applies the BytePlus face-reference block.
- Driving it with browser automation (claude-in-chrome) would almost certainly breach its "automated means" terms. We did not read Dreamina's ToS in full, so treat this as a strong caution rather than a confirmed clause.
- **No subscription is recommended** for the Claude-driven pipeline.
- A Dreamina Basic month ($15) for **manual** exploratory drafting by the owner is the one exception, if he wants to iterate by hand.

---

## 4. Self-hosting open models

| Model | Licence | Hardware | Time per 5 s clip | Cost per 5 s clip [D] | Quality vs Seedance 2.0 (people/hands/r2v) |
|---|---|---|---|---|---|
| Wan 2.2 14B I2V 720p | Apache-2.0 | 1× H100 80 GB | **~17.4 min** (Alibaba reference script, [T] runpod) | ~$0.77 at $2.65/h (Spheron 2026-11-18, [T]); ~$1.16 at RunPod $3.99/h | far below. No multi-image r2v of Seedance's kind; Wan 2.2 is about Elo 1033 (Wan 2.7 T2V) |
| Wan 2.2 14B + Lightning 4-step LoRA | Apache-2.0 | 24 GB+ | ~71 s at 640×640 on a 4090D; 5–7× faster than 20 steps | ~$0.05–0.15 | lower again: distilled, CFG off |
| MiniMax H3-Base (768p, 33B) | **Community licence excludes US, EU, UK and South Korea**, including "use of locally generated outputs" there; >$20M revenue needs authorization | pruned INT8/NVFP4 on 1× 80 GB; BF16 needs 4× H100 | 9.3 min on 2× RTX 5090 ([T]) | ~$0.20–0.40 | Near Seedance (base model only; 2K stage is API-only). **Licence risk:** our ads target US viewers, so using local outputs in the US looks excluded. Needs a lawyer read, or just use the API at $0.04–0.08/s. |
| LTX-2.x | community licence (free under $10M revenue) | 24–48 GB | fast | low | weak on photoreal people |
| HunyuanVideo 1.5 | Tencent licence | 24–80 GB | minutes | ~$0.10–0.30 | ranks ~1,199 on LMArena, below the field (not on AA I2V) |

GPU price references:
- Spheron H100 $2.65/h on-demand ([T] 2026-11-18).
- RunPod H100 SXM ~$2.69–3.99/h ([T] impekable 2026).
- Lyceum: 100 Wan 2.2 720p clips = 28.9 H100-hours = $135.68 ([T] 2026-10-30).

On top of GPU time come setup labour, idle billing, failed renders and storage.

**Verdict: do not self-host.**
- Rented-GPU cost per usable clip is **no lower** than kie's H3 at $0.04/s ($0.20 per 5 s), and is often higher.
- The open models that fit on one GPU are clearly worse at people and hands than Seedance 2.0.
- The one open model near Seedance quality (H3-Base) has a territory licence that conflicts with US ad use.

---

## 5. Method-level savings (often bigger than price)

### 5.1 Raise the keep rate (the biggest lever, −33%)

Our rejects are bad hands, oversized product, duplicated people and text drift. Most of these are **systematic** (caused by prompt, references or composition), not random noise. Each point of keep rate is worth about 1.5% of video spend.

| Lever | Practice | Expected effect |
|---|---|---|
| Image-first QA | Never send a first frame or reference set that has not passed the still-QA checklist: 5 fingers, scale anchor, one of each person. Stills cost $0.14 against $0.62–0.94 for a clip. | removes inherited defects |
| Scale | Keep the scale-guide reference. Describe the ornament's size against a hand ("fits in her palm, 5 inches across"). Avoid wide shots where the ornament must be tiny. | fewer oversized products |
| Duplicated people | Name each person once, give each reference one role ("@Image1 is the grandmother, the only elderly woman"), avoid crowd-like prompts, and reduce reference count (several H3/Seedance guides report fewer refs improve identity) | |
| Text drift | Keep the printed ornament out of motion-heavy shots. Make the name-legible beat a short, low-motion hold (≤4 s). Where the print must stay perfect, **composite the real print in post** (ffmpeg/PIL overlay) instead of re-rolling. | |
| Hands | Apply our existing LIMB RULE (state where each hand is and what it touches). Use "no hand" framing for product-face close-ups (R24 in the Oct research report). | |
| Pilot before batch | For each new concept, render 2 takes of each shot first and fix the prompt before rendering the rest. Do not fire 103 clips at once. | stops one bad prompt from multiplying |
| **Mini vs Fast A/B** | Same 10–15 shots on each, judged blind against our QA gates. Switch the default only if Mini's keep rate is ≥ 0.62× Fast's. | protects recommendation #1 |

Batch math [D]: going from a 43.7% to a 65% keep rate cuts billed seconds from ~492 to ~330 (−33%). At the Fast price that is $51.4 instead of $76.69; at the Mini price, $32.0.

### 5.2 Shorter clips

We pay per output second, with a 4 s minimum on Seedance 2.0. The batch average was ~4.8 s. Rendering 4 s wherever the shot allows (most body cards hold ≤3.5 s on screen) saves about **12–17%**.

### 5.3 Draft at 480p, then re-render the keeper

- **Seedance 2.0 / Fast / Mini:** a seed does **not** carry a 480p take to 720p. A 720p render with the same seed is a new roll. fal: "Fix for reproducibility (minor variation may still occur)" ([R]). Flick: "a normal 480p generation followed by a 1080p generation is two separate rolls" ([T]).
  - A 480p probe on Mini costs $0.18 per 4 s on AtlasCloud ([R]). It is only useful for **systematic** checks: composition, product scale, people count, camera move.
  - It cannot tell you whether the 720p roll will have good hands.
  - Use it once per *new prompt*, not per take.
- **Seedance 2.5 Draft mode** ([O]-sourced via [T] ComfyUI/Flick/AiuniVid, 2026-09) does reproduce the take: a 480p draft (billed as 480p), then a "draft-complete" final from the same seed and inputs within 7 days.
  - But the final is **1080p or 4K only**. On 2.5 that costs $0.103/s for the draft and **$0.569/s** for the 1080p final (official).
  - Per kept second this is **more expensive** than our current Fast 720p. **Not a saving** for us; use it only if we ever need 1080p 2.5 hero shots.

### 5.4 Cheap model for easy shots, premium for hero shots

Tier the shot list:
- **Story / emotion shots with no product text:** Mini, or H3 or Vidu if they pass the bake-off.
- **Product-in-hand close-ups:** Fast, or Seedance 2.0 standard for hero shots.

The 70/30 Mini/Fast blend at a 65% keep rate comes to about $37.7 per batch, −51% [D].

### 5.5 Upscaling vs generating higher

- **AtlasCloud Video Upscaler:** $0.018/s, to 1080p/2K ([R] MCP model info, 2026-11-27).
- **BytePlus Video Upscaler (on AtlasCloud):** from $0.003/s on the standard engine; the professional engine is ~10× ([R]).
- **AtlasCloud Seedance "720p-SR" tier:** a 480p source plus FlashVSR. The price is **not published**.

Generating Mini at 480p ($0.045/s) and upscaling to 720p comes to about $0.048–0.063/s (−60–69%) [D]. But at 480p the 5-inch ornament's names and faces fall to a few dozen pixels, and an upscaler **cannot restore the text**.
- **Use 480p+SR only for wide story shots with no product.**
- **Never use it for product shots.**
- We deliver 720p, so 1080p upscaling is optional.

### 5.6 Batch / off-peak / free credits

- **Vidu:** off-peak half price on Q3 reference ([O]).
- **Seedance 2.x on BytePlus:** no Flex or batch discount ([T]).
- **Free quotas:**
  - Wan 3.0: 30 s in Singapore ([T]).
  - kie.ai: 80 credits for new users ([R]).
  - Dreamina: free daily credits (web).
  - Google: 50 Flow credits a day (web).
  - BytePlus: none for Seedance.
- **AtlasCloud** advertises committed-use pricing for sustained volume ([R]). **Ask them for a quote**: 2,000+ s a month may qualify.

### 5.7 Stills (about 31% of the batch)

Nano Banana Pro edit costs $0.14/image ([ledger]). Cheaper alternatives:
- Seedream 5.0 lite on BytePlus: $0.035 ([O]).
- Nano Banana 2 edit on AtlasCloud: we paid about $0.08 ([ledger]).

Test them for character sheets only. Keep Pro for product-print fidelity, where our Oct report found typeface accuracy matters.

---

## 6. Risks

| Risk | Detail | Mitigation |
|---|---|---|
| Reliability / queues | Seedance 2.0 real-user success rate is 76%, median wait 4.6 min, vs Kling 3.0 Pro 100% and Veo 3.1 Fast 95% (Viralance, 1,677 generations, 2026-11-12, [T]). BytePlus individual accounts: 3 concurrent. fal new accounts: 2. Higgsfield Unlimited: 1. Failed jobs are free on BytePlus and most resellers. | keep two providers wired (AtlasCloud plus PiAPI or kie) |
| Price drift | AtlasCloud's 20% discount is open-ended, so Fast could go to $0.1935 and Mini to ~$0.121. kie calls its Seedance pricing "beta". Kie's H3 is 50% of official as a promo. | re-check the price card monthly; keep the ledger |
| Content filters | Seedance (official) blocks realistic face refs, and resellers' "portrait" lines may add their own review (PiAPI asset verification). Family/child scenes: we hit blocks before. Gemini blocks minors only in EEA/UK/CH, but blocks "certain recognizable people", and developers report credits charged on refusals. MiniMax: no charge on failed moderation. | keep child faces small or off-centre; never use real customer photos as refs without a verified-asset path |
| Commercial licence | BytePlus video model terms are reported as non-exclusive, non-transferable, revocable, **no IP indemnification** (customer indemnifies BytePlus), and no training competing models on outputs ([T] aivideobootcamp summary; the primary "Specific Terms for the BytePlus Video Generation Model Services" was not read). Vidu free tier is non-commercial; paid API is fine. Kling/Pika commercial use needs a paid plan. MiniMax H3 open weights are excluded for US use (self-host only). Reseller ToS sit on top of upstream terms. | read AtlasCloud's and the chosen second provider's ToS before switching (not done here) |
| AI labels | BytePlus outputs carry **C2PA** labels; Gemini outputs carry SynthID plus C2PA. Meta may show an "AI info" label on ads. | accept it; it is industry-wide |
| Data / privacy | Our refs pass through the reseller, then ByteDance or Google. The Gemini API paid tier is not used for training; the free tier is ([O]). BytePlus runs an opt-in "Data Collaboration Rewards" programme. | no real customer photos without consent |
| Payment from Vietnam | AtlasCloud works today. kie.ai worked before. BytePlus lists Vietnam but card support for VN-issued cards is unconfirmed, the $30 activation is non-refundable, and there is a reported VAT-ID barrier. TeamoRouter and others accept crypto. Kling's official API needs prepaid packs. | test any new provider with the smallest top-up |
| Model churn | Sora 2 API gone (2026-09-24), Veo 3.1 Gemini previews gone (2026-10-22), Omni 1.1 rerouted on 2026-12-03, Seedance 1.5 Pro retired 2026-11-11 on resellers | keep the model ID in one config value; budget a re-test each quarter |

---

## Sources (all read 2026-11-27 unless dated otherwise)

**Official**
- BytePlus ModelArk pricing: https://www.byteplus.com/en/product/modelark/pricing (docs updated 2026-10-23)
- BytePlus availability list (includes Vietnam): https://docs.byteplus.com/en/docs/ModelArk/availability
- BytePlus portrait / trusted-output rules: https://docs.byteplus.com/en/docs/modelark/seedance-portrait-asset-guide
- BytePlus payment FAQ (2026-08-18): https://ai.byteplus.com/en/help/article/what-payment-methods-does-byteplus-support · payment methods table: https://docs.byteplus.com/en/docs/byteplus-platform/docs-managing-payment-methods
- BytePlus Seedance 2.5 blog (US not available): https://www.byteplus.com/en/blog/dreamina-seedance2-5
- Gemini API pricing (Omni 1.2 Flash): https://ai.google.dev/gemini-api/docs/pricing · Omni reference limits: https://aistudio.google.com/docs/omni
- Vidu Open Platform pricing: https://platform.vidu.com/pricing
- Alibaba Model Studio Wan 3.0 blog: https://modelstudio.alibabacloud.com/intl/blog/wan3-ai-video-generation-model
- Dreamina Seedance pricing pages: https://dreamina.capcut.com/seedance/seedance-price · https://dreamina.capcut.com/seedance/seedance-2-5-pricing-2026
- Artificial Analysis I2V leaderboard: https://artificialanalysis.ai/video/leaderboard/image-to-video · T2V: https://artificialanalysis.ai/video/leaderboard/text-to-video

**Reseller price pages**
- AtlasCloud Seedance 2.0 Fast r2v (token rate $0.007168/1K): https://www.atlascloud.ai/models/bytedance/seedance-2.0-fast/reference-to-video
- AtlasCloud Mini r2v: https://www.atlascloud.ai/models/bytedance/seedance-2.0-mini/reference-to-video · Mini/Fast price card: https://www.atlascloud.ai/models/explore/seedance-2-lowest-price
- AtlasCloud MCP (`atlas_get_model_info`, `atlas_get_model_costs`): model prices, upscalers, Seedance 2.5 draft-complete, and our own cost ledger 2026-09-01 → 2026-11-27
- OpenRouter Seedance 2.0 Fast: https://openrouter.ai/bytedance/seedance-2.0-fast
- PiAPI Seedance 2.0: https://piapi.ai/seedance-2-0
- kie.ai Seedance 2.0: https://kie.ai/seedance-2-0 · Mini: https://kie.ai/seedance-2-0-mini · MiniMax H3: https://kie.ai/minimax-h3
- fal.ai Seedance 2.0 Fast r2v: https://fal.ai/models/bytedance/seedance-2.0/fast/reference-to-video
- WaveSpeed Seedance 2.0 Fast: https://wavespeed.ai/models/bytedance/seedance-2.0-fast/text-to-video
- Runware Seedance family: https://runware.ai/collections/family-seedance
- Segmind Seedance 2.0: https://www.segmind.com/seedance2 (2026-10-13) · https://www.segmind.com/models/seedance-2.0/pricing
- EvoLink Seedance 2.0: https://evolink.ai/seedance-2-0 · H3: https://evolink.ai/hailuo-3
- APIMODELS Seedance pricing (two-line structure): https://apimodels.app/access/seedance-api-pricing
- UnificAlly Seedance / Kling O3 / Hailuo: https://unifically.com/blogs/seedance-2.0 · https://unifically.com/models/kling-3.0-omni · https://unifically.com/models/minimax-hailuo
- Replicate Seedance 2.0 Mini (resolutions): https://replicate.com/bytedance/seedance-2.0-mini
- Higgsfield Seedance Unlimited: https://higgsfield.ai/blog/seedance-unlimited · add-on prices: https://geo.higgsfield.ai/blog/higgsfield-seedance-unlimited-plan-changes
- BytePlus Lumina Mini promo: https://ai.byteplus.com/lumina/en/video/seedance-2-0-mini

**Third-party**
- useapi.net, Seedance pricing every route (2026-11-13): https://useapi.net/docs/articles/seedance-2-api-pricing
- framesurfer, Seedance pricing (activation, packs, ended promo): https://framesurfer.com/blogs/seedance-2-0-pricing
- whichchineseai, ModelArk from outside China (2026-10-16): https://whichchineseai.com/guides/byteplus-modelark
- argolink, Mini prices across 6 providers: https://argolink.io/en/blog/seedance-2-0-mini-api-pricing · Kling 4.0: https://argolink.io/en/blog/kling-4-0-api-pricing
- beatapi, Seedance across 8 providers: https://beatapi.io/blog/seedance-2-0-api-pricing
- cellcog, Seedance face-reference refusals: https://cellcog.ai/blog/seedance-2-5-face-likeness-character-consistency
- the-decoder, Seedance 2.0 global rollout without US (2026-04-16): https://the-decoder.com/bytedance-rolls-out-seedance-2-0-to-100-countries-but-keeps-the-us-off-the-list
- aivideobootcamp, Mini launch and licence summary: https://aivideobootcamp.com/blog/seedance-2-0-mini-2026
- aivideoapis, ModelArk offline/Flex notes: https://aivideoapis.com/providers/byteplus-modelark
- Trustpilot, BytePlus reviews (VAT-ID barrier): https://www.trustpilot.com/review/byteplus.com
- whizi, Veo status and Dreamina plans (2026-11-14 / 11-21): https://whizi.io/resources/veo-3-price · https://whizi.io/resources/is-seedance-2-free
- s5labs, Gemini preview shutdowns: https://s5labs.io/resources/insights/gemini-api-veo-tts-preview-shutdowns
- Google AI forum, Omni Flash reference complaints: https://discuss.ai.google.dev/t/omni-flash-video-generation-is-currently-not-usable-as-a-serious-creative-workflow-tool/146264
- kreatorflow, Kling official prices (read 2026-10-30): https://kreatorflow.ai/guides/veo-3-vs-kling-vs-sora
- fal Kling 4.0 vs 3.0: https://fal.ai/learn/devs/kling-4-0-vs-kling-3-0
- wireflow, Hailuo pricing (2026-10-30): https://www.wireflow.ai/blog/hailuo-pricing · Wan 3.0 pricing (2026-11-17): https://www.wireflow.ai/blog/wan-3-0-pricing
- teamorouter, MiniMax H3 official price: https://teamorouter.com/blogs/minimax-hailuo-h3-api
- MiniMax H3 open weights and licence: https://superpowerdaily.com/posts/minimax-h3-opens-its-video-weights-but-not-where-many-developers-work · https://www.spheron.network/blog/deploy-minimax-h3-gpu-cloud
- RunPod Wan 2.2 guide: https://www.runpod.io/articles/guides/comfyui-wan-2-2 · Lyceum Wan 2.2 cost: https://lyceum.technology/magazine/running-wan-2-2-on-cloud-gpu-vram
- hokai, LTX-2.5: https://hokai.io/hub/models/ltx-2.5 · hiapi video API pricing (2026-10): https://hiapi.ai/en/blog/ai-video-generation-api-pricing
- morphed, 34 models cost per second: https://morphed.app/blog/ai-video-generation-cost
- Viralance, success rates and waits (2026-11-12): https://viralance.com/models
- Seedance 2.5 draft mode: https://comfyui-wiki.com/en/news/2026-09-25-seedance-2-5-draft-mode · https://flick.art/blog/seedance-2-5-draft-mode · https://aiunivid.com/en/blog/seedance-2-5-draft-mode
- zemith, Hailuo app plans (2026-11-14): https://www.zemith.com/en/learn/hailuo-pricing
- Runway, best video APIs (rankings 2026-11-03): https://dev.runway.com/learn/best-ai-video-generation-apis

**Not confirmed (flagged in the table):**
- kie.ai Seedance 2.0 Mini 720p rate
- Replicate Fast 720p rate
- EachLabs, Novita, AIMLAPI and Together current Seedance Fast/Mini rates
- AtlasCloud 720p-SR rate
- Seedance 2.5 Flash 720p on AtlasCloud
- Whether Higgsfield Unlimited is still on sale
- Dreamina's regional price for Vietnam
- Card acceptance for Vietnam-issued cards on BytePlus

---

## Addendum 2026-11-27: wider platform sweep (owner asked for every platform, not only kie/AtlasCloud)

Sources are Tavily searches from 2026-11-27. Most prices are the vendor's own page or a comparison blog [R/T]. Many of these sites are aggregators that publish referral or "cheapest" pages, so verify a price on the live model card before topping up.

**Seedance 2.0 at 720p, $/s, sorted by Mini price** (ours: AtlasCloud Fast $0.156)

| Platform | Fast 720p | Mini 720p | Realistic-face references | Source |
|---|---|---|---|---|
| APIMaster | from 0.042 | from 0.0227 | portrait review workflow; unclear | apimaster.ai/blog/cheap-seedance, seedance-2-5-pro-api (2026-10-06) |
| Volcengine Ark (China, CNY, savings plan) | 0.088 | 0.036 | blocked (official); China real-name required | suno.bi/seedance-api-pricing |
| Unifically | 0.0918 | 0.038 | not stated | unifically.com/models/seedance-2.0 |
| APIMart | 0.0856 | 0.039 (0.0229 discounted list, per kinovi) | not stated; Hangzhou company, prices "may be adjusted dynamically" | yir.ai/seedance-api-pricing |
| ToAPIs | 0.0897 | 0.0409 | not stated | toapis.com/blog/seedance-2-vs-2-5-pricing |
| Nereo / seedance.tv | 0.0864 | 0.0432 | not stated | seedance.tv/seedance-api |
| APIMODELS, Dreamina line | 0.137 | 0.048 | **no** (upstream rejects) | apimodels.app |
| Vectrust (CNY reseller) | 0.056 | — | not stated | suno.bi |
| ArgoLink | — | 0.0643 | not stated | argolink.io |
| BytePlus official / OpenRouter (+5.5% credit fee) | 0.121 | 0.0756 | **blocked**, except trusted Seedream outputs | argolink, saascrmreview |
| Replicate | — | 0.09 | not stated | argolink |
| PiAPI, less-restriction | 0.106 | 0.092 | **yes**, after asset review | piapi.ai |
| PiAPI, standard | 0.096 | 0.084 | no | piapi.ai |
| APIMODELS, seedance-2.0 line | 0.153 | 0.095 | **yes** (real-person line, asset://) | apimodels.app |
| kie.ai | 0.124 (≈0.112 with the +10% top-up bonus) | **not published at 720p** ("from $0.012/s" is a 480p rate with video input) | untested on our refs | kie.ai/seedance-2-0 (prices marked beta) |
| KreatorFlow (claims official BytePlus partner) | 0.0844 | 0.0674 | not stated | kreatorflow.ai/kie-ai-alternative |
| Kinovi | — | — (2.0 std 0.188) | not stated | kinovi.ai/blogs/kie-ai-alternatives |
| **AtlasCloud (current)** | **0.156** | **~0.097** | **yes, proven on our refs** | our ledger + model card |
| MuAPI | 0.15 | (0.08 at 480p) | "international/spicy" lines allow faces | YouTube/MuAPI |
| WaveSpeed | 0.18–0.20 | 0.12 | not stated | argolink |
| fal | 0.242 | 0.155 | users report AI-face rejections | apimodels |
| Runway Dev (official partner) | 0.24 | 0.15 | — | dev.runway.com (2026-11-24) |

**What this shows**
- On the cheap aggregator lines, Mini runs **$0.02–0.05/s**, 70–85% below what we pay. But almost all of them pass requests straight to ByteDance's standard route, which **refuses realistic face references**.
- Reports conflict on whether *AI-generated* faces pass that check:
  - APIMODELS: "synthetic faces do not trigger detection".
  - CellCog: photoreal AI faces were refused on Seedance 2.5.

  This is the one fact that decides the saving, and only a test settles it: 2–3 clips each on 2–3 of the cheapest lines (APIMart, Unifically, ToAPIs). At Mini prices, about $0.20 per test clip.
- **Lines that explicitly allow faces** cost about $0.09–0.10/s Mini: PiAPI less-restriction, APIMODELS seedance-2.0 line, AtlasCloud. Among those, switching saves under 10%.
- **AtlasCloud card note:** Seedance 2.5 Flash reference-to-video says "Images of real people are supported: URL inputs are automatically registered as assets". So AtlasCloud's own face route is official and extends to 2.5 Flash.

**Other models on aggregators (720p-ish, $/s):**
- Hailuo 2.3: $0.0248 (APIMart).
- MiniMax H3 768p: from $0.048 (APIMaster), $0.04 (kie).
- Kling 3.0 Turbo: $0.0672 (APIMart).
- Grok Imagine Video 1.5: from $0.064 (APIMaster).
- ModelsLab: Kling 2.5 Turbo $0.042; self-hosted Wan 2.2 / LTX in a $149/month unlimited plan.
- Crazyrouter, CometAPI, EvoLink, RunAPI, Yotta: gateways, prices per model page.

**Risks with small aggregators:**
- Prepaid balances held by small companies.
- "Beta" or promo prices.
- Routes that can disappear.
- Unclear commercial licence or terms of service.
- Mitigation: top up the minimum, keep AtlasCloud as fallback, and log every call in the ledger.

### Reputation check (2026-11-27, Tavily; Trustpilot counts are small, so treat them as signals, not proof)

| Platform | Entity / location | Trustpilot | Notable evidence | Verdict |
|---|---|---|---|---|
| AtlasCloud | New York (1540 Broadway); claims SOC I/II; status page | 3.7 (7–9 reviews, mostly 5★) | We have used it with no issue; LinkModel calls it "legitimate"; card, Alipay, crypto | **Low risk** (our baseline) |
| Unifically | US (contact@unifically.com) | 3.5 (7) | Replies to negative reviews within ~24 h; Telegram support praised | **Moderate**; untested |
| kie.ai | NEXUSAI SERVICES LLC, Denver, US; refund policy, credits never expire | **2.1 (16)** | Repeated reports of tasks stuck at 99% with credits held; one report of image-to-image silently dropping reference images; their own docs admit "occasional instability"; 14-day file retention | **Moderate–high risk**; cheap, but needs timeout and refund handling |
| PiAPI | PiAPI (known since 2024 as an unofficial Midjourney wrapper) | n/a | Long-running; earlier business wrapped unofficial APIs; Crozdesk 46/100 | **Moderate**; its face-review line is the attraction |
| APIMart | **Anguilla** registration; Hangzhou operator per Kinovi; prices "may be adjusted dynamically" | 3.0 (3): 2× "SCAM, APIs not working, no support" (Mar–Apr 2026), 1× "API works, discounts fake, support silent" (Oct 2026) | Scam-detector 34.8/100 | **High risk**; cheapest but avoid prepaying more than a test amount |
| APIMaster | unclear; pays by **USDT / Epay only**; sells "90%-off OpenAI keys" | n/a | Grey-market key-reseller model; testimonials look boilerplate | **High risk**; avoid |
| ToAPIs | unclear; Stripe, crypto, Alipay | n/a | API-catalogue score 44/100 ("developing"); marketing claims only | **Unknown → high**; test only |
| KreatorFlow | small; contact is a personal email (harry@…); says "official BytePlus partner" (unverified); top-ups from $20 | n/a | Publishes OpenAPI specs; claim unverified | **Unknown**; probably routes the standard face-blocking API |
| APIMODELS, Nereo, ArgoLink, Yir, MuAPI, Vectrust | mostly unclear | n/a | Mainly SEO comparison pages written by the sellers themselves | **Unknown** |

**Rule:**
- Only platforms with a named company, a refund policy and a card payment option qualify for real use.
- Never prepay more than a test amount ($5–20) on an unknown aggregator.
- Keep AtlasCloud as the fallback.
