# Meta ad copy method (every text element), 2026-12

Researched 2026-12-05 for MJ4U video ads (35 s emotional story films, sales campaigns optimized for purchase, US 25-65, FB + IG Feed at 4:5, Stories and Reels at 9:16). Sources were read with Tavily extract before citing. Evidence grades:

- **STRONG**: Meta first-party docs (Ads Guide, Business Help Center, Transparency Center, developer docs) or a controlled test / large dataset.
- **MODERATE**: credible industry dataset or practitioner test with real numbers.
- **WEAK**: opinion, anecdote, vendor claim without method.

A first-party spec is STRONG evidence of **what is visible**. It is not evidence that a length **performs** better. Keep those two apart when reading this doc.

---

## Summary: the method in 10 lines

1. Every text element has one job. Video captions tell the story. Primary text frames it and names the product. Headline names the product benefit. Description is spare. Button says what happens next. Nothing repeats another element word for word.
2. Primary text line 1 is the hook and must work alone in **40 characters or fewer**, because Reels shows only about 40 (FB) to 44 (IG) characters (Meta Ads Guide).
3. The first **125 characters** must name the product ("suncatcher") and the personal detail ("breed and name"), because Feed cuts there behind "See more" (Meta Help Center).
4. Whole primary text: **about 120-250 characters**, 2-3 short blocks with line breaks. Cut the 6-8 fact bullets to one fact line of 2-3 facts. The current 593 characters is nearly 5x Meta's 125.
5. Headline: **27 characters or fewer** (Facebook Feed spec), a plain product-plus-benefit phrase, not a second story line.
6. Description: **25 characters or fewer**, optional, never carries anything the ad needs. Meta lists no description length for any of our six placements; treat it as often hidden.
7. Button: **Shop Now** for these sales ads. "See details" is the one alternative worth a later test.
8. On-video captions (9:16): Meta asks to keep text out of the **top 14%, bottom 35% and 6% each side**. Our house lower-third zone (y 1300-1520) sits inside Meta's bottom 35%. This is a real conflict: see B6 and the open questions.
9. Never address the viewer's grief, loss or a dog's death ("your dog", "you lost"); third person about the characters only (Meta personal attributes policy, and Meta removes ads that "exploit users' personal hardships"). No fake urgency, price or deadline in C0.
10. In a concept test keep one primary text, one headline, one description per ad, all Advantage+ text features off, so the video is the only variable. Copy gets its own round on the winning video: first short vs current long, then hook angle; only then add 3-5 distinct text options to a winner.

---

## Part A. Findings by question

### Q1. Meta's own specs: what shows, where, and how long

**Field roles (Meta's words).** "Primary text is the main copy above the ad creative, and headline is the bold copy below the ad creative." "Description is the secondary copy below the headline." Source: [Creative best practices for text in ads](https://www.facebook.com/business/help/223409425500940). STRONG.

**General recommendation.** "The recommended text length for most placements is 125 characters for the Primary text field, 40 characters for the Headline field and 25 characters for the Description field. However, text in ads may be further truncated across various placements and devices. Keep text in ads as short as possible to limit truncation." Same page also says: "Primary text in ads should span 1-3 lines at most." STRONG (as Meta's guidance; Meta gives no performance data on this page).

**Per placement, video ads, from the Meta Ads Guide** (all read 2026-12-05):

| Placement (video) | Primary text | Headline | Description | Source |
|---|---|---|---|---|
| Facebook Feed | 50-150 | 27 | not listed | [Ads Guide FB Feed video](https://www.facebook.com/business/ads-guide/update/video/facebook-feed) |
| Instagram Feed | 125 | not listed | not listed | [Ads Guide IG Feed video](https://www.facebook.com/business/ads-guide/update/video/instagram-feed) |
| Facebook Stories | 125 | 40 | not listed | [Ads Guide FB Stories video](https://www.facebook.com/business/ads-guide/update/video/facebook-story) |
| Instagram Stories | 125 | not listed | not listed | [Ads Guide IG Stories video](https://www.facebook.com/business/ads-guide/update/video/instagram-story) |
| Facebook Reels | 40 | 55 | not listed | [Ads Guide FB Reels video](https://www.facebook.com/business/ads-guide/update/video/facebook-facebook-reels) |
| Instagram Reels | 44 | not listed | not listed | [Ads Guide IG Reels video](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) |
| Ads on Facebook Reels (overlay format, not ours) | 60 | 10 | not listed | [Ads Guide FB Reels overlay](https://www.facebook.com/business/ads-guide/update/image/facebook-facebook-reels-overlay) |

All STRONG for "recommended visible length". "Not listed" means the Ads Guide gives no number for that field on that placement; it does not prove the field is hidden. Third-party summaries agree with this table ([toco.marketing](https://toco.marketing/resources/meta-ad-specs), [adsuploader](https://adsuploader.com/blog/meta-ad-copy-specs)).

**Where each field actually shows on our six placements:**

- **Facebook Feed (4:5)**: primary text above the video, cut at roughly 125 characters with "See more"; below the video a footer with headline, (sometimes) description, and the button. Meta notes the whole footer (headline, description, button, URL) is hidden on mobile Feed only for Awareness objectives or reach/video-view/engagement goals ([FB Feed video spec](https://www.facebook.com/business/ads-guide/update/video/facebook-feed)). We run Sales, so our footer shows. The footer thumbnail "is sourced directly from the video thumbnail chosen by advertisers" ([Engagement video spec](https://www.facebook.com/business/ads-guide/video-views/facebook-video-views?toggle0=No)). STRONG.
- **Instagram Feed (4:5)**: primary text sits as the caption below the video, after the account name, cut early with "more". The button bar sits directly under the media. Headline is not listed for IG Feed video. STRONG for the spec; how much of the headline renders here is not documented, check Advanced preview.
- **Stories (9:16)**: full screen; the button sits at the bottom. FB Stories lists primary 125 and headline 40; IG Stories lists only primary 125. Meta reserves the bottom 35% for UI ([FB Stories video spec](https://www.facebook.com/business/ads-guide/update/video/facebook-story)). STRONG.
- **Reels (9:16)**: primary text is an overlay at the bottom of the frame, about 40-44 characters before "more"; FB Reels also shows a headline (55); the button and the profile sit over the bottom of the video. Meta: leave "14% of the top, 35% of the bottom, and 6% on each side" free "to avoid cropping key elements or covering them with the profile icon or call-to-action" ([FB Reels](https://www.facebook.com/business/ads-guide/update/video/facebook-facebook-reels), [IG Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels)). STRONG.
- **Description on mobile**: Meta lists a description length (25-30) only for general guidance and for Marketplace, Search, in-stream and Audience Network, not for any of our six video placements. Practitioners say it is "often hidden on mobile" ([Coinis](https://coinis.com/how-to/best-way-to-put-text-on-facebook-ad), [jupitron](https://jupitron.ai/specs/facebook-ad-character-limits)). The spec part is STRONG, the "hidden" part is MODERATE. Treat description as optional.
- **No hard maximum**: Meta does not reject long text, it truncates it ([text best practices](https://www.facebook.com/business/help/223409425500940)). Third parties cite a 63,206-character technical cap (WEAK, not on a Meta page I could read).

**Blank fields:** "If you leave the text in your ad creative blank, then text may be pulled from the website URL ... and you may not be able to edit the pulled text" (same Help Center page). In the API, a missing description is scraped from the link; "Use an empty string with single space for blank description" ([Asset Feed Spec options](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/asset-feed-spec/options)). STRONG. So never leave a field empty by accident.

### Q2. Short vs long primary text: what the evidence says

There is **no large, recent, public controlled test of primary-text length for ecommerce purchase ads**. What exists:

| Evidence | What it found | Conditions | Grade |
|---|---|---|---|
| Meta Help Center | "Primary text ... 1-3 lines at most"; "keep text as short as possible" | Guidance only, no data shown | STRONG as guidance, not as proof |
| [AdEspresso $1,000 test](https://adespresso.com/blog/facebook-ad-copy-length-experiment) | 7 texts, same ad otherwise, ~$143 each, 14 days. "Mid to long ad text produced the lowest CPA." One sentence and bullets+emoji were "significantly" more expensive. Worst text cost 2.4x the best per lead. AdEspresso also says "ad text only has a minor effect on ad performance with the image or video and the headline having the most influence." | Lead gen (free ebook), US 1% lookalike, desktop + mobile, old (pre-Reels era). Small spend per arm. | MODERATE (real but small and old, different goal) |
| [NextAfter / Hoover Institution](https://www.nextafter.com/experiments/how-long-form-copy-on-facebook-ads-affects-conversion-vs-short-form-copy) | Long-form copy lifted conversion rate 0.35% to 0.50% (+42%), 891,721 sample, 100% confidence reported | Ebook offer for a think-tank audience, 2017-2018 | MODERATE (large n, but narrow audience, old) |
| [Randomized field experiment, Journal of Business Research 2022](https://www.sciencedirect.com/science/article/abs/pii/S014829632200741X) | Randomized field experiments, 800,000+ people: "adding informative claims to an ad reduces the click-through rate (CTR) by between 24.8% and 43%" | One startup's first campaign in a new country, display social ads, CTR not purchases | STRONG design, narrow scope |
| [Lee, Hosanagar, Nair, Management Science 2018](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2290802) | 106,316 Facebook brand posts: emotional/brand-personality content raises engagement; informative content (price, deals) alone lowers engagement but helps when combined with personality content; deals drive click-throughs | Organic posts, not paid ads | STRONG (large, peer reviewed), indirect |
| [AdMakeAI, 262 long-running ads](https://admakeai.com/blog/facebook-ad-copy-examples) | 68% of ads live 60+ days run past 125 characters; median 198.5 | Survival is not performance; small sample | WEAK |
| [Copyhackers](https://copyhackers.com/2019/01/long-facebook-ad-copy) | Long copy helps low-awareness audiences and new products; "crappy copy never works" | Opinion with one case | WEAK |

**Reading it honestly.** Old lead-gen tests favor mid-to-long text. A large randomized experiment found that piling informative claims into an ad cuts CTR. Meta's own guidance says short. Nothing here tests a 35-second emotional story video where the video already carries the message. Our bullets are exactly "informative claims"; the JBR result is the closest warning against them.

**Considered or gift purchases.** I found no test showing that long primary text helps gift or memorial purchases. The argument for long copy (low awareness, new product, objections to answer) is practitioner opinion (WEAK). For us the landing page is where the 6 facts belong; the ad only needs to answer the first question a viewer has ("can it be my dog?").

**Cold vs warm.** Practitioner claims that cold audiences prefer short hooks and warm audiences tolerate detail ([AdAmigo](https://www.adamigo.ai/blog/ultimate-meta-ad-copy-length-testing-guide)) have no data behind them: WEAK.

### Q3. Structure for copy that sits on a video

- **Hook above the fold.** Supported by the truncation specs (STRONG for visibility). Meta's own creative research favors emotional hooks in the first two seconds of video ([Meta, AppsFlyer, Dentsu report](https://www.facebook.com/business/news/report-state-creative-optimization-meta-appsflyer-dentsu-creative), STRONG as Meta internal data, method not published).
- **Complement, do not restate, the video.** No controlled test found (WEAK). The logic: on Reels and Stories the viewer sees the video and about 40 characters, so copy that repeats the captions wastes the only text slot. In Feed, a reader who taps "See more" should get something the video did not give: the product name and what can be personalized.
- **Emotion plus one informative line.** Lee, Hosanagar and Nair: informative content works best combined with emotional content (STRONG, organic). Binet and Field's IPA databank: emotional campaigns are linked with more profitable long-term growth, rational ones with short-term sales ([summary](https://www.alexmurrell.co.uk/summaries/les-binet-and-peter-field-the-long-and-the-short-of-it)) (MODERATE for us: brand campaigns, not single DTC ads).
- **Line breaks.** No controlled test on line breaks alone (WEAK). Our engine already enforces arrays of lines; keep it, with short blocks.
- **Emoji and bullets.** In AdEspresso's test, the bullets+emoji version was among the most expensive (MODERATE, one small lead-gen test). No reason to use bullets in a 2-3 line text.
- **Specificity.** Concrete facts ("over 100 breeds", "up to 6 dogs") beat vague claims in copywriting lore (WEAK), and they are the facts that answer "can it be my dog?". One fact line is enough.
- **Social proof.** Only real, countable proof. Meta's policy bans deceptive claims and fake testimonials (see Q6). We have none to cite yet, so none.
- **Frameworks (PAS, AIDA, hook-story-offer).** Widely used, but I found **no controlled evidence** that any of them beats another on Meta (WEAK). PAS ("problem, agitate") is risky for us: agitating grief comes close to the personal-attributes and "personal hardships" lines. Our structure is closer to hook-story-offer, and the story is already in the video.

### Q4. Andromeda and Advantage+: does copy diversity matter, and how to test

- **Andromeda is retrieval.** "When someone opens Instagram or Facebook, Andromeda ... scans tens of millions of ads and selects a few thousand strong candidates ... From there, models like GEM choose and rank the ads" ([Demystifying Creative Diversification, Meta, 2025-12-16](https://www.facebook.com/business/news/demystifying-creative-diversification)). Meta reported +6% recall and +8% ads quality ([Engineering at Meta, 2024-12-02](https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine)). STRONG.
- **Diversity means different concepts, not reworded text.** Meta: "Creative iteration might produce two ads with identical visuals, but different text CTAs, while creative diversification would generate two distinctly different pieces of creative". Iteration "should not replace true creative diversification" (same Meta page). STRONG. Our C0 slate (10 distinct concepts) is the diversification Meta asks for. Text variants of one video are iteration.
- **Text generation lift.** Meta: campaigns using its text generation feature "deliver a 3% higher CTR" (same page). STRONG source, but Meta's own internal number, no method, CTR not purchases.
- **Multiple text options.** Up to 5 primary texts, 5 headlines, 5 descriptions; "Multiple text options allow the ad system to optimize for delivery and performance using variations of the text options provided, based on individual preferences identified by machine learning models" ([text best practices](https://www.facebook.com/business/help/223409425500940)). STRONG. Ads Manager shows "partially optimized" until 3 primary texts are added ([Jon Loomer](https://www.jonloomer.com/qvt/how-many-primary-text-variations), MODERATE). Loomer: "this isn't a split testing tool. You won't see which combination works best", only a per-text breakdown ([Loomer](https://www.jonloomer.com/meta-ads-creative-optimization), MODERATE).
- **Does Meta use primary text for targeting?** Meta says diversified creative "with different themes and messages" helps its AI reach relevant audiences ([Meta, Andromeda diversification](https://www.facebook.com/business/news/the-creative-advantage-unlocking-the-power-of-diversification-with-meta-andromeda)). STRONG that creative content shapes who sees the ad. Claims that Andromeda reads caption text, OCR and audio into one vector ([LinkedIn article](https://www.linkedin.com/pulse/inside-meta-andromeda-ai-retrieval-engine-rewriting-facebook-akram-qydif)) are not confirmed by Meta: WEAK.
- **Advantage+ text features and our opt-out.** Meta: "If you use Advantage+ creative enhancements, such as text improvements, then the text you upload may be adjusted. Some enhancements are turned on by default" ([text best practices](https://www.facebook.com/business/help/223409425500940)). In the API, `text_optimizations` means "text options you provide appear as primary text, headline or description when it's likely to improve performance. We may add a caption introduction from your headline options and highlight key sentences" ([Advantage+ creative, developers](https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/advantage-creative/get-started)). STRONG. Our `engine/upload_round.py` sets every key in `config/creative_features_optout.json` to OPT_OUT, including `text_optimizations`, `text_generation`, `enhance_cta`, `inline_comment` (relevant comments), `reveal_details_over_time`, `show_summary`, `product_tags`, `site_extensions`, `creative_stickers`, and reads them back after upload. So our fields stay in their own slots and Meta adds no text.
- **API shape for multiple texts.** `asset_feed_spec.bodies`, `titles`, `descriptions` arrays of `{"text": ...}` ([Asset Feed Spec](https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/asset-feed-spec)). STRONG. Our creatives already use `asset_feed_spec` with `optimization_type: PLACEMENT` and `asset_customization_rules` (9:16 vs 4:5 video), with one body, title and description. A developer report says combining placement customization rules with multiple bodies (`DEGREES_OF_FREEDOM`) fails for images ([GitHub issue #870](https://github.com/facebook/facebook-python-business-sdk/issues/870)). WEAK (one report, images). Test on one ad before relying on it.
- **Test copy separately from video?** Meta does not publish a rule. Standard test design (change one variable) says yes. In C0 the variable is the concept, so one fixed text per ad. If several text options were added, Meta would steer delivery per text, and a concept's result would mix "which video" with "which text". Recommendation: one text per ad during concept rounds; copy gets its own round on the winning video (WEAK as evidence, but sound method).

### Q5. Headline and description

- **Specs**: headline 27 on FB Feed, 40 on Stories and most others, 55 on FB Reels; description 25 general ([Ads Guide](https://www.facebook.com/business/ads-guide/update/video/facebook-feed), [Help Center](https://www.facebook.com/business/help/223409425500940)). STRONG.
- **Role**: Meta calls the headline "the bold copy below the ad creative". Its own text-generation help page warns: "We will show variations of your primary ad text when we predict that it can improve performance. For that reason, your description should only contain non-essential information" ([Create an ad with text generation](https://www.facebook.com/business/help/497610041230617)). STRONG.
- **Benefit vs product name**: I found no controlled Meta test (WEAK). The practitioner consensus is "benefit first, specific, short". For a product most people have never seen, the headline also has to say what it is. Use product + benefit: "Personalized dog suncatcher" or "Any breed, their dog's name".
- **Personalization in the headline**: no test found (WEAK). Policy limit: Meta bans implying knowledge of the viewer's name or attributes ("Billy Taylor, get this t-shirt with your name in print!" is a violation; "We print customizable t-shirts and stickers with your name" is allowed) ([policy](https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes)). STRONG.
- **Current K01 headline** "Maple's breed and name, in the morning sun" is 42 characters: cut on FB Feed (27). Current description is 57 characters, over the 25 guidance.

### Q6. Gift, emotional and memorial specifics

- **Personal attributes policy** (Transparency Center, updated 2024-06-27): ads "must not contain content that asserts or implies personal attributes", including "physical or mental health (including medical conditions)" and "vulnerable financial status". Ads can't "Imply that the advertiser is aware of someone's personal attributes or the personal attributes of their family". Allowed: "Use 'you/your' language without a personal attribute." Examples: "Depression counseling" allowed, "Depression getting you down? Get help now." not allowed ([Privacy Violations and Personal Attributes](https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes)). STRONG.
- **Grief is not on the list by name**, but Meta's Community Standard adds: "we remove ads that exploit users' personal hardships, appear to make negative or inaccurate characterizations about them" ([Privacy Violations, Community Standards](https://transparency.meta.com/policies/community-standards/privacy-violations)). STRONG. "Lost your best friend?", "your dog who passed", "missing your dog?" imply a hardship and a family attribute. Third person about the film's characters ("Sam missed Maple") describes a story, not the viewer. Meta also says ads that imply attributes lead "to negative experiences and lower ad engagement (for example, fewer clicks, views and conversions)" ([Help Center, personal attributes](https://www.facebook.com/business/help/2557868957763449)). STRONG.
- **Tone**: Meta's own internal data links "emotional storytelling, human presence, and text overlays" with 9:16 video and audio to "16% lower CPA, 29% higher conversion rate" ([Meta report](https://www.facebook.com/business/news/report-state-creative-optimization-meta-appsflyer-dentsu-creative)). STRONG as a Meta claim, method unpublished. The copy should match the film's register: warm, quiet, specific; no hype words, no exclamation marks, no "perfect gift!!" (WEAK, style judgment).
- **Urgency**: Meta's misleading-claims and unacceptable-business-practices enforcement targets fake countdowns and false scarcity; practitioner guides agree only real, honored deadlines are safe ([adsuploader](https://adsuploader.com/blog/meta-ad-guidelines), [auditsocials](https://www.auditsocials.com/blog/meta-ad-misleading-claims-personal-attributes-prohibited-content-policy-2026)). MODERATE (secondary summaries of Meta policy). Rule: a delivery-cutoff line only when the date is real and on the landing page; none in C0 (plan rule: no offer, price or deadline).

---

## Part B. Every text element of a Meta video ad

### B1. Primary text

- **Where**: above the video in FB Feed; caption under the video in IG Feed; bottom overlay on Reels; Stories per placement.
- **Visible**: ~125 Feed (FB Feed spec 50-150), 40 FB Reels, 44 IG Reels, 125 Stories. STRONG.
- **Rule**: line 1 ≤ 40 characters and a complete hook; first 125 characters name the product and the personal detail; total about 120-250 characters; 2-3 short blocks; one fact line; no bullets, no emoji, no price, no "you" plus loss.

### B2. Headline

- **Where**: bold line below the video (FB Feed footer, FB Stories, FB Reels).
- **Visible**: 27 FB Feed, 40 FB Stories, 55 FB Reels; not listed for IG Feed, IG Stories, IG Reels video. STRONG.
- **Rule**: ≤ 27 characters, product + benefit, readable without the video. Not a repeat of line 1 or of an on-video caption.

### B3. Description (link description)

- **Where**: under the headline in some layouts; not listed for any of our six video placements.
- **Visible**: 25 general guidance; often not rendered on mobile. STRONG spec, MODERATE "hidden".
- **Rule**: ≤ 25 characters, non-essential, one fact. Never empty (Meta would scrape the page).

### B4. Call-to-action button

- **Options**: a fixed Meta list; you cannot write your own label ([Madgicx glossary quoting Meta](https://madgicx.com/glossary/call-to-action), MODERATE). For the Sales objective the usual set includes Shop now, Order now, Buy now, Get offer, Learn more, See details, Sign up, Subscribe ([adship.ai summary of Meta Help Center](https://www.adship.ai/blog/call-to-action-examples-ads), MODERATE). The Ads Guide shows the list per objective under "View available calls to action" ([IG Feed video page](https://www.facebook.com/business/ads-guide/update/video/instagram-feed)).
- **Evidence**:
  - AdEspresso: any button beat no button; no button cost ~2.5x per lead; Download beat Learn More and Sign Up for an ebook ([AdEspresso CTA test](https://adespresso.com/blog/best-cta-facebook-ads)). MODERATE, lead gen.
  - Meta shows inside Ads Manager that "See details" "drives up to 2.3% higher CVR compared to 'Learn more'" and has made it a default. Reported by [AdManage](https://admanage.ai/blog/meta-see-details-cta-vs-learn-more) (12,048 ad sets: cost per purchase level, slight lean to See details) and [Jon Loomer, 2026-10-12](https://www.facebook.com/jonloomerdigital/videos/which-cta-button-should-you-use-meta-is-finally-giving-us-a-helpful-tip-suggesti/1423104025901923). I could not read the Meta wording on a public Meta page: MODERATE.
  - I found **no test of Shop Now vs Learn More for gift or emotional products**. WEAK either way.
- **Rule**: Shop Now (matches a product page, matches the purchase objective). Keep `enhance_cta` and `creative_stickers` off so Meta does not swap it or add "X% off" stickers: Meta says Enhance CTA can change CTA stickers and add "X% off" or "Free shipping" ([About Advantage+ creative](https://www.facebook.com/business/help/297506218282224)), which would be false for us. Later, test Shop Now vs See details on a winner.

### B5. Display link (URL shown)

- **Where**: Feed footer on some layouts. Meta: "In addition to your website URL, you can include a display URL in your ad. The display URL allows you to show a shortened link" ([About destination links](https://www.facebook.com/business/help/152143699744690), search-result text; the page itself failed to load for extraction). MODERATE. In the API it is `link_data.caption`, which "must be an actual URL" and is not used on Instagram ([Ad Creative Link Data](https://developers.facebook.com/docs/marketing-api/reference/ad-creative-link-data?version=v25.0)). STRONG.
- **Evidence on performance**: none found. WEAK.
- **Rule**: optional. If set, `madejustforyou.net` (never a misleading domain). Not worth a test.

### B6. On-video text (burned-in captions)

- **Meta guidance**: "Your video ads should communicate clearly without sound"; "Internal tests showed that adding captions to videos ads increased video view duration by an average of 12%" ([Meta for Business, mobile video ads](https://www.facebook.com/business/news/want-to-better-video-ads-for-mobile-well-show-you-how)). STRONG source, but an older undated Meta page. Same page: "early results suggest that 70% of mobile video-watching is done with sound on" in its tests.
  - **Conflict with our caption doc**: `research/reference/short-form-caption-design.md` says the "+12% view time" figure was REFUTED. The figure is on Meta's own page, so it is real as a Meta internal claim. What is fair to say: old, internal, method not published. Grade MODERATE.
- **Safe zones (9:16)**: keep "14% of the top, 35% of the bottom, and 6% on each side" free of text and logos ([Ads Guide Reels/Stories](https://www.facebook.com/business/ads-guide/update/video/facebook-facebook-reels)). STRONG. At 1080x1920: top 0-269 px, bottom 1248-1920 px, sides 65 px.
  - **Conflict with our house rule**: CLAUDE.md places captions in "top strip ~y 250-470 or lower third ~y 1300-1520". The lower third sits fully inside Meta's bottom 35% (from y 1248), where the Reels primary text overlay, headline, button and profile sit. The top strip starts 19 px inside Meta's top 14%. Our caption doc also uses a TikTok-based bottom band (~350 px), far smaller than Meta's 672 px. On 4:5 Feed there is no UI overlay on the video, so the conflict is only on 9:16.
- **Length and timing**: Meta publishes no per-card word or time numbers that I could find (WEAK). Our house pace rules (≤ 2.5 w/s, ≤ 8 words, ≥ 1.5 s, ≤ 2 lines) stand.
- **Rule**: keep house rules, but on 9:16 move the lower caption zone above y 1248 or verify in Meta's Advanced preview on Reels that no card sits under the text overlay or button. Owner decision (see open questions).

### B7. End card text

- No Meta research specific to end cards found (WEAK). Meta's general creative advice is to brand and show the product early rather than only at the end (Meta "build for sound off" guidance above).
- **Rule**: one line: product + the personal detail ("Their breed. Their name." plus the product name and logo), inside the 9:16 safe zone. No URL needed (the button does that), no price in C0. It must not repeat the headline word for word.

### B8. Reels and Stories overlays (what Meta puts over the video)

- **Reels**: profile and page name, the primary text overlay (≈40-44 characters, then "more"), FB headline, the button; all in the bottom 35% and right side icons. STRONG (safe-zone wording names "the profile icon or call-to-action").
- **Stories**: button at the bottom; top shows the profile and "Sponsored". STRONG.
- **Rule**: nothing important under y 1248 on 9:16; line 1 of primary text must make sense even if it is the only text shown.

### B9. Thumbnail / cover

- The Feed footer thumbnail comes from the chosen video thumbnail (STRONG, Ads Guide). Videos autoplay, so the cover mostly matters when autoplay is off and in the footer.
- AdEspresso reports that "testing video thumbnails can halve the costs" ([AdEspresso](https://adespresso.com?p=68855)) with no method shown: WEAK.
- **Rule**: thumbnail = a frame with the faces and the panel, no text on it. Our uploader already passes a thumbnail per ratio.

### B10. Ad name

- Internal: shown in Ads Manager and reports, not in the ad. It becomes visible to the public only if you put `{{ad.name}}` into URL parameters, because then it appears in the landing-page URL ([Creahive](https://www.creahive.com/guides/meta-ads-naming-conventions), MODERATE). Our uploader sets no `url_tags`, so ad keys stay private.
- **Rule**: keep ad keys as ad names; if UTMs with `{{ad.name}}` are ever added, keep names free of anything we would not show customers.

### B11. Page name / brand line

- The Facebook Page name (and IG account name) shows at the top of every ad with "Sponsored". It is set on the Page, not per ad. Nothing to write; check the Page and IG profile names read "MadeJustForYou" (or the brand we want shown). No evidence on performance (WEAK).

### B12. Text Meta adds automatically

From [About Advantage+ creative](https://www.facebook.com/business/help/297506218282224) (STRONG) and the [developer reference](https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/advantage-creative/get-started) (STRONG):

| Feature | What it adds | Default per Meta | Our status |
|---|---|---|---|
| Text improvements (`text_optimizations`) | Moves your text options between primary text, headline, description; may add a caption intro and highlight sentences | Third parties report on by default | OPT_OUT |
| Text generation (`text_generation`) | Up to 5 AI variations of primary text and headline | Setup tool | OPT_OUT |
| Enhance CTA (`enhance_cta`) | Swaps CTA stickers; can add "X% off", "Free shipping" | Not stated | OPT_OUT |
| Create sticker CTA (`creative_stickers`) | Image sticker on the button, single video ads | Off by default | OPT_OUT |
| Reveal details over time (`reveal_details_over_time`) | Surfaces website details after a few seconds (IG Stories, FB Reels, FB Feed) | "may be turned on by default" | OPT_OUT |
| Show spotlights / summaries (`show_summary`, `show_destination_blurbs`) | Website text and images on IG Stories and Reels | "may be turned on by default" | OPT_OUT |
| Add product tags (`product_tags`) | Catalog tags, IG Feed only | On with an eligible catalog | OPT_OUT |
| Relevant comments (`inline_comment`) | Shows a comment under the ad | Not stated | OPT_OUT |
| Add text overlay / templates | Text overlays on images | Image formats | OPT_OUT |
| Site links (`site_extensions`) | Extra links | Not stated | OPT_OUT |

A third party reports that since February 2026 all new Sales campaigns start with every enhancement on ([AdMove](https://www.admove.ai/blog/meta-advantage-creative-best-practices-for-2026), WEAK). Our uploader opts out explicitly and reads the result back, so this does not affect us. Meta also says test enhancements may apply if the account opted in to "test new optimizations in advertising settings" regardless of ad-level choices ([text best practices](https://www.facebook.com/business/help/223409425500940)). Check that account setting once.

### B13. How the elements work together

One message, split by job, no repeats:

| Element | Job | K01 example |
|---|---|---|
| On-video captions | The story, beat by beat (causal chain) | "Missing Maple, Sam still avoided the sunny spot." ... "So Mom joined him in Maple's sun." |
| Primary text line 1 | A hook that frames the film from a new angle | "Mom knew exactly where it had to hang." |
| Primary text body | What the product is and what is personal | "a suncatcher with Maple's breed and name" |
| Primary text fact line | 2-3 facts that answer "can it be mine?" | "Over 100 breeds, up to 6 dogs, made to order." |
| Headline | Product + benefit in 27 | "Personalized dog suncatcher" |
| Description | One spare fact, 25 | "100+ breeds, up to 6 dogs" |
| Button | Next step | Shop Now |
| End card | Brand + product, one line | product name, logo, "breed and name" |

Check: read primary text line 1, the headline and the first caption card together. If two say the same thing, rewrite one.

---

## Part C. The MJ4U method

### C1. Character budgets

| Element | Budget | Why | Grade |
|---|---|---|---|
| Primary text line 1 | ≤ 40 characters | FB Reels 40, IG Reels 44 visible | STRONG (visibility) |
| Primary text, first 125 | Must contain product word + "breed and name" | Feed truncation at ~125 | STRONG (visibility) |
| Primary text total | ≈ 120-250 characters, hard cap 300 | Meta "1-3 lines", JBR (claims cut CTR) vs AdEspresso/NextAfter (longer won for lead gen); our call | WEAK-MODERATE (judgment; test it) |
| Fact line | 1 line, 2-3 facts | JBR informative-claims result | MODERATE |
| Headline | ≤ 27 characters | FB Feed spec | STRONG (visibility) |
| Description | ≤ 25 characters, optional | Help Center general spec; not listed for our placements | STRONG (spec) |
| CTA | Shop Now | Sales objective, product page; no gift-specific test | WEAK-MODERATE |
| On-video text, 9:16 | Outside top 14%, bottom 35%, sides 6% | Ads Guide | STRONG |
| End card | 1 line, inside safe zone | none | WEAK |

### C2. Template (primary text)

```
[Line 1, ≤ 40 chars: hook from the film's world, third person, no "you" + loss]

[Line 2-3, product named: what was made and what is personal (breed and name)]

[Fact line: 2-3 closed-list facts, comma separated, ends "made to order."]
```

Headline: `[product] ` or `[personal detail], [benefit]`, ≤ 27. Description: one fact, ≤ 25. Button: Shop Now.

### C3. Checklist (run on every ad before upload)

1. Line 1 ≤ 40 characters and makes sense alone.
2. "suncatcher" (or the product word) and "breed and name" appear inside the first 125 characters.
3. Total primary text ≤ 300 characters (target 120-250).
4. No bullets, no emoji, at most one fact line.
5. Headline ≤ 27, description ≤ 25, neither empty.
6. No "you/your" next to loss, death, grief or a pet that passed; no question about the viewer's feelings. Third person only for characters.
7. Facts only from the closed list. No "glass" without "style", no "from your photo", no price, offer or deadline.
8. Primary text line 1, headline and caption card 1 do not repeat each other.
9. Names and pronouns in the copy match the cast on screen (casting rule).
10. Advantage+ features all OPT_OUT (uploader read-back passes); account-level "test new optimizations" off.
11. 9:16 cut checked in Advanced preview: no caption card under the Reels text overlay or button.

### C4. What to test, in order

1. **Now (C0)**: nothing in copy. One text per ad, same structure across all 10 ads, so the concept is the only variable. Apply the new short format to all ads at once (not to some), so copy length does not differ between concepts.
2. **First copy round, on the winning video**: short (this method, ~200 characters) vs long (current format, ~590). Same video, same headline, separate ad sets with equal budgets, judged on settled-day cost per purchase. This answers the owner's question with our own data.
3. **Second round**: hook angle of line 1 (story-frame vs product-first vs character line), keeping the winning length.
4. **Then**: Shop Now vs See details.
5. **At scale**: on a proven ad, add 3-5 distinct primary texts (different angles, not paraphrases), knowing Meta then optimizes per person and stops being a clean test.

---

## Part D. K01 example rewrites

Current K01: primary text 593 characters (3 story lines, 6 bullets, a close), headline 42, description 57.

All three versions below use only closed-list facts, third person, no glass claim, no photo claim, no offer. Counts were checked with a script.

**Version A: story frame (212 characters, line 1 = 38)**

```
Mom knew exactly where it had to hang.

Right above Maple's patch of sun: a suncatcher with Maple's breed and name.

Stained-glass style acrylic in an ash wood frame. Over 100 breeds, up to 6 dogs, made to order.
```

**Version B: product first (212 characters, line 1 = 41)**

```
A suncatcher with Maple's breed and name.

Sam and his mom hung it above the sunny spot where Maple slept. The next morning, they sat there together.

Over 100 breeds. Names up to 12 characters. 4, 6 or 8 inches.
```

Line 1 is 41, one over the FB Reels figure and under IG Reels 44. Acceptable; trim to "Maple's breed and name, in a suncatcher." only if Reels previews cut it badly.

**Version C: shortest, Reels-proof (124 characters, line 1 = 31)**

```
They hung it where Maple slept.

Stained-glass style suncatcher with Maple's breed and name. Over 100 breeds. Made to order.
```

**Headlines (pick one per ad)**: "Personalized dog suncatcher" (27), "Any breed, their dog's name" (27), "Breed and name, in the sun" (26).

**Descriptions**: "100+ breeds, up to 6 dogs" (25), "Made to order, 4 to 8 in" (24).

**Button**: Shop Now.

Recommended default for the C0 format: Version A (story frame that does not repeat the captions, product named early, one fact line). Version C is the "short" arm if the owner wants a length test later.

---

## Part E. Open questions and weak spots

1. **Caption zone conflict (owner decision).** Meta's 9:16 safe zone excludes the bottom 35% (y ≥ 1248). Our house lower third (y 1300-1520) sits inside it. Options: move the lower zone to about y 1030-1240 on 9:16 only, or keep it and verify in Advanced preview on Reels per ad. Our C0 ads are already live as drafts with the current zones.
2. **Primary-text length for purchase ads with story video** has no public controlled evidence. Our own short-vs-long test (C4 step 2) is the only way to settle it.
3. **Headline and description rendering** on IG Feed, IG Stories and IG Reels video is not documented ("not listed"). Check Ads Manager Advanced preview per placement once and record what renders.
4. **The +12% captions figure**: Meta's page states it; our caption doc calls it refuted. Update that doc's wording to "Meta internal, old, method unpublished".
5. **"See details" +2.3% CVR**: reported as Meta's in-product claim by two third parties; I could not read it on a public Meta page.
6. **Multiple text options with placement rules via API**: one developer report says it fails for images. Test on one paused ad before planning a copy round that needs per-placement text.
7. **Account-level "test new optimizations" setting**: confirm it is off, since Meta says it can apply test enhancements regardless of ad-level choices.
8. **Grief wording edge cases**: Meta does not list bereavement by name. "Exploit users' personal hardships" is the operative line. When unsure, keep the loss in the characters' story and out of any sentence that could be read as about the viewer.
