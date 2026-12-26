# Viral gift-reaction videos to remake with a PhotoFigure figure (2026-12-26)

Goal: find real, high-engagement gift videos we can remake with the key-frame swap (our person, our figure at
true size, an ordinary home), ranked by how well they fit the swap and the owner's gift-ad rules.

How this was made:
- Engagement comes from three places, each named on its row: the Apify pull of 2026-12-26
  (`APIFY-GIFT-VIDEOS-2026-12-26.md`, `apify-gift-videos-2026-12-26.json`), a Firecrawl read of the post page on
  2026-12-26 (TikTok pages only; Tavily could not open TikTok or Instagram), or a news article (named, with its date).
  "unknown" means no source gave the number.
- No video was downloaded or watched. The "what happens" beats come from the caption, the post page and news
  write-ups. Timestamps are estimates from the length and the write-ups. **Watch each pick before a cut proposal**:
  `v2v_cuts.py` sets the real clips.
- Already in the repo (downloaded 2026-12-24, ranking file lost in the wipe): `reference/candidates/` C01-C10 and
  `candidates/longlist/` L11-L23 (TikTok/YouTube ids in the file names). C01 is the @elle.nic grandma + doll we
  already remade (PFN-C01-V2V). None of the picks below is in that set, except where noted.

## 1. Fit criteria (from the swap pipeline)

Each criterion turns a rule in `scripts/pipeline/V2V-SWAP-PIPELINE.md` (V2V) or the 2026-12-24 entries in
`research/reference/PIPELINE-LESSONS.md` (PL) into a check on the source video.

| # | Criterion | What a good source has | Source line |
|---|---|---|---|
| F1 | Gift size does not matter, the hold does | Any gift size works with the key-frame method. What matters is a clear hold: the gift sits in two hands, on a lap or on a table, held still for a while, not waved around. | V2V "Key-frame method": "Use it when the figure is a different size from the original prop"; PL 2026-12-24 "a doll 3x bigger than our figure cannot be shrunk by sd26 ... key-frame method" |
| F2 | Clean beat edges | Calm moments every 4-8 s where hands are still (no motion blur, nothing half done), so key frames can sit there. | V2V step 3 "split into 4-8 s beats at natural pauses"; "Pick edge frames on clean moments: no motion blur, nothing half done" |
| F3 | Few cuts, no dissolves inside a beat | One continuous take, or a few hard cuts. Each cut is a separate clip; a beat never crosses a cut or dissolve. Montages of many people = many swaps. | V2V section 1 "no job crosses a cut or a dissolve"; key-frame step 3 "never inside a dissolve" |
| F4 | Figure stays the same size | Distance from camera to the gift stays about the same. Big push-ins or the gift moving toward the lens make the size drift between key frames. | V2V "The figure is the same size in every key frame ... within 15 %"; PL 2026-12-24 "figure grew between beats" |
| F5 | Little hand occlusion | Fingers wrap the gift lightly; the figure's face stays visible most of the time. Hands rummaging in a bag or hugging the gift to the chest hide it. | V2V pass 2 "replace the figurine every moment it is seen"; held-figure rule (figure in the hand, contact shadows) |
| F6 | Ordinary phone-filmed home | Handheld phone, flat room light, plain walls, everyday clutter. Not lamp-lit, moody or cinematic. | V2V "The room is an ordinary home as a phone films it"; PL 2026-12-24 "too cinematic, no normal home looking like that" |
| F7 | Soft source quality | Ordinary phone video (720-1080 px, some noise). A very sharp source makes our frames look AI. | V2V "Nothing sharper than the source"; PL 2026-12-24 "face looking too perfect, AI flags" |
| F8 | One or two faces to recast | Each person on screen gets a cast portrait and a different face. One giftee plus one giver is cheapest. | V2V section 2 "Make the person clearly different from the original"; "A room reference keeps every person present" |
| F9 | Length 15-60 s | Cost is about 5 cents a second; C01 was 51 s for ~$2.67. Beats under 4 s are slowed, not padded. | V2V key-frame "Measured" line; "A clip under 4 s is slowed to 4 s" |
| F10 | Readable acting | The reaction is in the face and hands (eyes wet, hand to mouth, laugh), not only in the voice. The animate prompt is written from a 0.5 s motion read; small emotion words only. | V2V "Read the motion every 0.5 s"; "Small emotion words only"; "shoulders shaking is refused as over-acting" |
| F11 | Family story (owner rule) | Someone in the family gives it; family is in frame or audible. Never the giftee alone. | `CLAUDE.md` "Gift ads show family connection" |
| F12 | Product has a reason (owner rule) | The gift is unwrapped, given, held up, looked at or displayed. The figure only appears where the story puts it. | `CLAUDE.md` "The product appears only where the story gives it a reason" |
| F13 | Emotion varies (owner rule) | Across the slate: tears, laughter, surprise, joy. Not every pick a sad one. | `CLAUDE.md` "Emotion varies with the beat" |

What has worked so far (`ads/ADS.md`): the grandma + doll remake (PFN-C01-V2V, realistic family figure, 27.8 s cut)
and the laughing man (PFN-TT-V2V, caricature figure, 15.1 s). Both are one older person, one held gift, handheld
phone at home. The owner said "long video even worked better" on the TT build.

Score key (swap fit, 1-5): 5 = one take, steady hold, 1-2 faces, home phone look; 3 = workable with extra beats or
clips; 1 = not worth it.

## 2. Ranked shortlist

### 1. Teddy bear with his late mother's voice (Father's Day)
- URL: https://www.tiktok.com/@camrynn26/video/7653943881918074125 (TikTok, @camrynn26 "Just Camrynn")
- Engagement: 2.2M views (Firecrawl page read, 2026-12-26; TikTok discover page lists 2.2M). Likes, shares: unknown.
  Posted around Father's Day 2026.
- Length: unknown (watch to confirm).
- What happens (from caption and TikTok summary, estimate): 0-3 s a man opens a gift bag or box from his partner;
  3-10 s he lifts out a teddy bear; ~10-20 s he squeezes it, hears his late mother's voice, freezes, eyes fill;
  end: he holds the bear to him, the giver reacts off camera. Caption: "Just a boy who misses his mom (he loved it btw)".
- Original gift: plush bear, ~30-40 cm.
- Who: a grown man (dad) and his partner filming. Family connection: yes, a gift for Father's Day from his family,
  about his mother.
- Emotion: surprise, then tears, then warmth.
- Swap fit: **4**. Single giftee, phone at home, the gift is held in both hands for most of the clip (F1, F5, F8 good).
  Risks to the score: he may hug the bear to his chest (F5), and the voice is the reveal; our figure has no voice.
- PhotoFigure product: **realistic family figure** of his late mother (or of him as a boy with her, from one old photo).
- Story angle: "He hadn't seen her face since the funeral. Then he opened this." The voice beat becomes the moment
  he sees her face in his hands. Captions carry what the voice did.
- Risks: the voice was the original hook; without it the reveal must read from his face. Check that the bear is
  not squeezed or hugged for long. Creator consent if we copy it 1:1.

### 2. 90-year-old grandma gets the doll she never had
- URL: https://www.youtube.com/shorts/hjMlrRK5yCA (YouTube Shorts repost by Focus on the Family; credits "Clip via X
  @positivesideofx"). Original TikTok creator: unknown (FaithPot and InspireMore, Dec 2025, describe a granddaughter's
  TikTok).
- Engagement: 4,252,459 views, 278,473 likes (Firecrawl page read, 2026-12-26; posted 2026-12-11). Shares unknown.
  InspireMore Facebook post 2025-12-21.
- Length: 52 s.
- What happens (InspireMore, FaithPot): 0-5 s text sets it up (grew up on a farm in the Depression, never had a
  doll); 5-15 s she opens a box on Christmas morning; ~15-30 s she sees the doll and breaks down; 30-52 s she holds
  the curly-haired doll on her lap, crying and thanking the family.
- Original gift: baby doll, ~40-50 cm.
- Who: grandma, granddaughter filming, family around. Family connection: yes.
- Emotion: surprise, then tears of joy.
- Swap fit: **4**. Same shape as our proven C01 (seated grandma, doll on the lap, phone at home), so the key-frame
  recipe is known. Lap hold is steady (F1, F2). Text overlay at the start must be removed or covered.
- PhotoFigure product: **realistic family figure**: her and her late husband from their wedding photo, or her as a
  girl from her one childhood photo.
- Story angle: "She never had a doll. At 90, we gave her something better: the two of them." Keeps the "gift she
  never got" hook.
- Risks: very close to PFN-C01 (same format twice in one account). Original creator unknown, so we cannot ask
  permission; find the TikTok before building. Repost may be cropped and low-res (good for F7, check it is not
  under 720 px).

### 3. Groom gets a framed photo of his bride trying on her gown, from his mother
- URL: https://www.tiktok.com/@devongracezitek/video/7558545020052114718 (TikTok, Devon Zitek; also linked as
  @devonisgrace)
- Engagement: 746,880 views, 103,257 likes, 2,196 shares, 701 comments (Firecrawl page read, 2026-12-26). Newsweek
  reported 525,000+ views and 77,000+ likes earlier.
- Length: unknown (watch to confirm).
- What happens (Newsweek): his mother hands him a gift after the wedding; he opens it and finds a framed photo of
  Devon trying on her wedding gown for the first time; he is speechless and emotional. He now keeps it on his desk.
- Original gift: framed photo, ~13x18 cm.
- Who: groom, his mother (giver), bride filming. Family connection: yes, three people, mother to son.
- Emotion: surprise, then soft tears and a smile. A happy beat, which balances the grief picks.
- Swap fit: **4**. Frame held flat in two hands at chest height is about our figure's size, so even the cheaper
  video-edit route may work (F1). Likely one take. Check whether the frame is tilted away from camera (F5).
- PhotoFigure product: **realistic family figure** of the bride in her gown (or the couple).
- Story angle: "My mother-in-law gave him the moment he never got to see." Joy, not grief.
- Risks: the reveal is "it's a photo of her"; with a figure the viewer must see the gown on the figure. Wedding
  setting may be a hotel room, not a home (F6).

### 4. Widow opens a blanket made from her late husband's shirts
- URL: https://www.tiktok.com/@sharingitwithstacey/video/7181658396041694510 (TikTok, "Sharing it with Stacey",
  formerly @staceycallanfit)
- Engagement: 4M+ views, 335,000 likes, ~9,000 comments (Firecrawl page read, 2026-12-26). Newsweek: 4M views,
  310,690 likes. Shares unknown. Posted 2022-12-27.
- Length: unknown.
- What happens (Newsweek): the daughter gives her widowed mother a box at Christmas; mom opens it, sees the shirts,
  bursts into tears; she holds the blanket. Caption "Merry Christmas Mom. #missingmydad".
- Original gift: shirt quilt, ~120x150 cm, folded in a box.
- Who: mother and daughter (filming). Family connection: yes.
- Emotion: tears.
- Swap fit: **3**. Box opening at home is ideal, but a blanket unfolds and covers her lap and hands (F5), and the
  big-to-small change needs every beat redrawn. Use only the box-opening part (first beats), then end on the held
  figure.
- PhotoFigure product: **realistic family figure** of her late husband (or the couple).
- Story angle: "Her first Christmas without Dad. We brought him home."
- Risks: posted Dec 2022 (just outside 2023-2026). Grief-heavy; pair with a laughter pick in the same test.

### 5. Wife gives husband a figurine of her late dog (maker's clip)
- URL: https://www.tiktok.com/@thefigurinestudio/video/7689271343799438605 (TikTok, The Figurine Studio)
- Engagement: 199,100 views, 5,425 likes, 757 shares (Apify pull 2026-12-26). Posted 2026-09-25.
- Length: 16 s.
- What happens (caption, estimate): the maker's text tells the story (her dog of 8 years died of organ failure a
  month ago; her husband ordered a figurine); the clip shows the figurine and her reaction.
- Original gift: resin pet figurine, about our size.
- Who: wife, husband (giver). Family connection: yes.
- Emotion: tears, then comfort.
- Swap fit: **5**. The gift is already a small figurine, so the size stays the same and a plain figure pass may do
  (F1, F4). Short and cheap (F9). Check whether it is a maker's montage with cuts (F3).
- PhotoFigure product: **pet figure** (our realistic pet style).
- Story angle: "He couldn't bring her dog back. So he brought her this." Husband to wife.
- Risks: a direct competitor's own ad; copying it 1:1 is a brand and rights risk. Use the format, recast fully.
  Same maker's 751,700-view clip (https://www.tiktok.com/@thefigurinestudio/video/7643102173273902350, 17 s, 38,000
  likes, 5,751 shares, Apify 2026-12-26) shows the same format can reach 750K.

### 6. Pet owners receive plush copies of their pets that died (montage)
- URL: https://www.tiktok.com/@mypetsies/video/7222060455055854890 (TikTok, Petsies brand)
- Engagement: 15M+ views, ~838,000 likes (Firecrawl page read, 2026-12-26; a TikTok card in a Tavily result shows 838.4K). Posted 2023-04-15.
- Length: about 30 s (TikTok player "00:30").
- What happens: a montage of 4-6 owners, each opening a box and realising the plush looks like their dead pet;
  several cry.
- Original gift: custom plush, ~25-35 cm.
- Who: owners, often with partner or kids filming. Family connection: mixed per clip.
- Emotion: surprise, tears.
- Swap fit: **3**. Many cuts and many faces (F3, F8): each kept clip is its own swap. Pick the 2-3 clearest clips
  (one seated owner, box on the lap) and build a 15 s cut.
- PhotoFigure product: **pet figure**.
- Story angle: "When they realised who it was." Montage of family members giving pet figures.
- Risks: brand ad (Petsies), rights. Similar Cuddle Clones montage:
  https://www.tiktok.com/@cuddleclones/video/7258026669255200046 (788K views, 108.7K likes, 18.7K shares, 5,795
  comments, posted 2023-07-20; Tavily research summary of the page, 2026-12-26).

### 7. Siblings recreate their 1990s family portrait for their parents' 50th anniversary
- URL: not found (TikTok @emmrycloth2, Tawnya Van Houten; Newsweek "Siblings Save '90s Family Photo for Decades").
- Engagement: close to 1M views (Newsweek). Likes, shares unknown. Posted December 31 (year per article; check).
- Length: unknown.
- What happens (Newsweek): the four grown kids hand their parents the framed recreation; mom bursts into laughter
  ("That's hilarious"), dad points as he recognises it.
- Original gift: framed photo, ~20x25 cm.
- Who: mom, dad, four grown children. Family connection: strong.
- Emotion: **laughter**, then warmth. The best non-sad pick found.
- Swap fit: **3** (unconfirmed until watched). Two faces react (F8: two recasts), frame held between them. Likely a
  table or sofa at home (F6).
- PhotoFigure product: **caricature figures** of the four kids in their 90s outfits, or a **realistic family figure**
  of the parents' wedding photo.
- Story angle: "We gave them the four of us, the way they remember us." Laugh first, then the tear.
- Risks: URL not confirmed; find the post before any work.

### 8. Dog recognises a plush of her late sister
- URL: https://www.tiktok.com/@thestadlerfam/video/7709549305618517262 (TikTok, @thestadlerfam)
- Engagement: 1.5M views, 242,700 likes, 6,055 shares (Apify pull 2026-12-26). Posted 2026-11-18.
- Length: 44 s.
- What happens (caption): a plush of their dead chihuahua Madi arrives from @Mywooleverfriend; the living dog Rue
  sniffs it and recognises Madi; the owner films, moved.
- Original gift: felt or plush dog, ~20 cm, about our figure's size.
- Who: owner (filming) and dog. Family connection: weak (owner and pet only).
- Emotion: surprise, tenderness.
- Swap fit: **3**. Gift is near our size on the floor or sofa (F1, F4), but a dog sniffing a resin figure is less
  believable than a soft toy, and the dog moves fast (F2).
- PhotoFigure product: **pet figure**.
- Story angle: "She still knew her sister."
- Risks: the swap must keep the dog's reaction plausible; no family member on screen (F11 fails unless the family
  is added in a beat).

### 9. Woman gets a Lalaloopsy doll on Christmas morning
- URL: https://www.tiktok.com/@heyyalldolls/video/7723259575268429086 (TikTok, @heyyalldolls)
- Engagement: 1.7M views, 411,800 likes, 8,768 shares (Apify pull 2026-12-26; Firecrawl read 1.6M+ views, 412,820
  likes). Posted 2026-12-25.
- Length: 62 s.
- What happens (caption): "Mollie was so surprised and so happy"; she unwraps a rare Lalaloopsy doll (Cloud E. Sky).
- Original gift: doll, ~30 cm.
- Who: Mollie and the giver (relation unknown). Family connection: unknown.
- Emotion: surprise, joy.
- Swap fit: **3** (unwatched).
- PhotoFigure product: **caricature figure** of someone she loves, or of her.
- Story angle: joy, "I will never top this gift".
- Risks: collector content; the joy is about a toy she wanted, which a personal figure changes. Lower story fit.

### 10. Portrait of his late father holding the baby he never met
- URL: not found (TikTok @lexx.luxx, Alexis Prue; Fox News and WPDE).
- Engagement: 2.8M+ views (Fox News); 2.7M (WPDE). Likes, shares unknown. Posted early 2022.
- Length: unknown.
- What happens (Fox, WPDE): for his birthday, his wife hands Andrew a wrapped portrait; he unwraps it and cries as
  soon as he sees his father holding their newborn daughter.
- Original gift: framed painted portrait, ~30x40 cm.
- Who: husband, wife filming, baby nearby. Family connection: strong.
- Emotion: tears.
- Swap fit: **4** on staging (seated unwrap, held frame), unconfirmed.
- PhotoFigure product: **realistic family figure**: grandpa holding the baby (needs a merged source photo; check the
  store can make it from two photos).
- Story angle: "Dad never got to hold her. Now he always will."
- Risks: 2022, outside 2023-2026; URL not found; a two-photo merge may not be a product we sell.

### 11. Bride's mother-in-law gives her gold bangles on the wedding morning
- URL: https://www.tiktok.com/@itsgups/video/7416398470442978592 (TikTok, Gurpreet Kaur)
- Engagement: unknown (Newsweek, 2024-09-27, gives no number).
- Length: unknown.
- What happens (Newsweek): the mother-in-law hands her two black boxes; she opens one engraved bangle and breaks down.
- Original gift: jewellery box, ~8 cm, our size.
- Who: bride and mother-in-law. Family connection: yes.
- Emotion: tears of joy.
- Swap fit: **4** (small box, close-up, likely one take), unconfirmed.
- PhotoFigure product: **realistic family figure** of the couple, or of her late mother.
- Risks: engagement unknown; cultural wedding setting, not a plain home.

### 12. Dad gets a Build-A-Bear with his late mum's voice (Christmas)
- URL: not found (TikTok @summerhammond, indy100 2021-12-27).
- Engagement: 2.6M views, 400,000+ likes (indy100). Shares unknown.
- What happens: dad, joking "a Build-A-Bear?", squeezes it, hears "hello darlin'", breaks down.
- Original gift: plush bear.
- Who: dad, daughter filming. Family connection: yes. Emotion: laughter into tears (good arc).
- Swap fit: **4** on staging, unconfirmed. Same angle as pick 1.
- Risks: 2021, URL not found. Keep as a backup to pick 1.

### Also seen, not shortlisted
- Kitten in a gift bag, @erinwithan.e (13.5-14.3M views on TikTok cards; Yahoo/AOL write-up): live animal, not
  swappable. Useful as a pattern (gift bag reveal, husband giggles).
- 74th-birthday car (Instagram mrs_deel, 173M views), PS5 and car reveals: big gifts, no figure story.
- Grandkids give grandma her viral-video money (@kaylee.marina, 3.2M likes): money, not an object.
- Product demos and hampers in the Apify top 80 (photo spheres, gift boxes, canes): ads, not reactions.
- Instagram top rows we could not open (eve.rsphere anniversary 169M, toribug20 bear 18.5M, juixxe 12.9M): Tavily and
  Firecrawl could not read Instagram. Worth a manual look: toribug20's bear (a memory bear from @fionaraquel) may be
  a strong pick if it is a family gift.

## 3. Patterns in the most engaging gift videos

1. **The gift ties to a person who is gone or far away.** Most of the high-view sentimental picks (shirt blanket
   4M, voice bear 2.2M and 2.6M, portrait 2.8M, Petsies 15M, doll she never had 4.25M) carry a missing person or a
   missed childhood. Sources: Newsweek, Fox, indy100, Firecrawl page reads above; Yahoo Lifestyle on Build-A-Bear
   voice videos as a holiday trend.
2. **The setup is told in text in the first seconds**, then the reveal. "My 90-year-old grandma never got a doll",
   "My husband's father passed away before our daughter was born". The viewer knows what the gift means before it
   is opened. Industry guidance agrees: TikTok's creative guidance says over 63% of top click-through ads show the
   key message in the first 3 seconds and puts the hook in the first 6 s (dreamaspect.co and segwise.ai summaries
   of TikTok's best practices; the 63% figure is from 2020 TikTok data).
3. **The reveal is quick; the reaction holds.** In the write-ups the gift is seen within the first quarter of the
   clip and the rest is the reaction (tears, hand to mouth, hugging the giver). That is good for the swap: long,
   steady holds after the reveal.
4. **The giver is part of the shot.** The filmer laughs or cries off camera, or the giver hugs the giftee at the
   end (Prue, kitten, voice bears). This is the family connection the owner asks for.
5. **Ordinary phone footage at home.** Every pick is handheld, living-room or kitchen light, Christmas or a
   birthday. Nothing is lit like an ad.
6. **Shares follow strong emotion.** In the Apify top 50 non-ad videos, the median share rate is 0.93% of views and
   the median like rate 7.4%; the emotional reactions run higher on likes (dog plush: 16% likes, 0.40% shares). The product demos in the same pull get many views but low likes per view (cane seat 7.9M views,
   0.24% likes). Source: Apify pull 2026-12-26, own count.
7. **Length:** the top 50 non-ad videos in the Apify pull have a median length of 27 s (28 of 50 are 30 s or less);
   the top 20 run longer (median 68 s), because a few long family stories went very big. Our 15-30 s cuts sit in
   the common band. Source: Apify pull 2026-12-26.
8. **Laughter is rarer but present** (anniversary photo recreation, "Build-A-Bear?" joke before the tears, the
   grandma deadpan gift videos). A laugh-then-tear arc fits the owner's "emotion should vary".

## 4. Top 3 to build next

1. **Teddy bear with his late mother's voice (pick 1, @camrynn26, 2.2M views).** A grown man crying over his
   mother is a strong, fresh angle for the realistic family figure, and it is a man, so it does not repeat the
   grandma ad. One giftee at home, held gift: the key-frame method we already proved. Watch it first to check
   the bear is held out, not hugged.
2. **Groom gets the photo of his bride from his mother (pick 3, 747K views, 2,196 shares).** A happy, not sad,
   family moment (mother to son, bride filming): it gives the slate the joy beat the owner wants. The frame is close
   to our figure's size, so the build may be cheaper.
3. **Wife's late dog as a figurine (pick 5, 199K views) or the Petsies montage (pick 6, 15M).** Opens the pet
   figure line with a format that is already a figurine reveal, so size and hold match with almost no risk. Recast
   fully so it is not a copy of a competitor's ad.

Hold for later: the 90-year-old doll (pick 2) is the most proven shape but repeats PFN-C01; use it if the grandma
ad wins and we want a second version. The 90s family portrait (pick 7) is the best laughter story but its post is
not found yet.

Before any build: confirm the exact video with the owner, download it into `reference/`, run `v2v_cuts.py`, and
check a real product reference exists for the figure type (CLAUDE.md "No real product reference, no paid generation").
