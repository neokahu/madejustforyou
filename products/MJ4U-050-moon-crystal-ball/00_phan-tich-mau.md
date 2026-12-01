# 00 Analysis of the reference: MJ4U-050 moon crystal ball

Built with the team flow `mj4u-setup:mj4u-teeinblue-recreate` (0.36.0). Started 2026-11-30.
Folder deviation: this repo keeps products in `products/<ID>-<slug>/`, not the team's `07-justmade4u/products/_clone-test/`; same files, same names.

## Times
- Start: 2026-11-30
- Sent to Gate A: 2026-12-02 (passed same day: overflow accepted, disc kept)
- Launch: -
- Fix rounds after launch: -

## Reference
- URL: https://trendingcustom.com/products/our-moon-the-night-we-got-married-psnl-crystal-ball-night-light-heartfelt-anniversary-gift-for-her-for-him-23106957
- Personalizer: Customall (shop `we1xpn-ya`, product 10079048565056). Config saved: `00_cong0/cau_hinh_mau.json` (packed format, 4,105 tokens).
- Prices: 2.4 in $29.99, 3.2 in $39.99, 4 in $64.99.

## Base product
- Chosen: Printway CBNL "Crystal Ball Night Light" (`00_cong0/bang_cho_phoi.md`, sizes match 3 of 3 within 0.06 in).
- Template, mockup, print notes, base cost, shipping: NOT YET READ. Needs the Printway seller page (logged in) > "Template mockup" (Lark folder with `Mockup.tif` and print file).

## Mechanic
- Reference uses a Customall MoonPhase layer driven by the date field ("Select the date to display the moon phase", style `mp16`).
- Teeinblue has a native Moon Phases layer (help article 874b43): date picker, default location, moon type and color, renders up to 3240 x 3240 px. Use it; location change off (US only).

## Reference layout (measured from config, canvas 840 x 960, output 4200 x 4800 JPEG, white on black)

Reference print guide `clipart-goc/2026-02_DkXpmG404D__hdsu-moi.jpg`: white design on black inside a red dashed circle. Same kind of round engraving file as Printway, so we map their 840 x 960 layout into our 1500 px circle (scale by the circle, not the canvas).

| Layer (reference) | Type | Box x, y, w, h (of 840 x 960) | Font, size | Form |
|---|---|---|---|---|
| bg | image `bg-1.png`: black with "OUR MOON" title at top | 0, 0, 840, 960 | baked text | none (excluded from mockup) |
| pre | image `ourmoon.png` ("OUR MOON" title only) | 0, 0, 840, 960 | baked | none |
| HD | image `hdsu-moi.jpg` (hidden guide) | 0, 0, 840, 960 | | none, hidden |
| MoonPhase #1 | moon from date, style mp16 | 191.8, 204.0, 455, 455 | | "Choose Anniversary Date ( Start with Year > Month > Day )", required, placeholder "Select date", help "Select the date to display the moon phase", default 2019-02-04 |
| MoonPhase #1 Date | date text, auto from the moon date | 261.5, 680.1, 323.6, 38.1 | custom sans 30, white, stroke 1.5 | auto-fill, format from template |
| quote | clipart image (4 quotes on the live form, 3 in this config, + blank) | 197.8, 765.4, 442.9, 85.0 | baked | "Choose The Quote", placeholder "Please select an option", default "The night you & I became us" |
| custom quote | text, shown only when quote = blank (`00-trong`) | 115.2, 758.7, 609.3, 84.3 | custom sans 34 to 50, multi-line | "Enter Your Custom Quote", max 35, help "Please INPUT BLANK SPACES between the texts to ensure the best look." |
| Name #1 | text, left of the moon | 6.2, 397.6, 207.1, 68.4 | script 68, white, stroke 0.5 | "Person's Name #1", required, max 12, default Charlie, help "Please use standard English only and exclude emojis. If you don't want to include text, please hit a space bar." |
| Name #2 | text, right of the moon | 626.3, 397.6, 207.1, 68.4 | script 68 | "Person's Name #2", same rules, default Sophia |
| Templates | "Choose Date Format": MM.DD.YYYY, DD.MM.YYYY (image tiles) | | | the two templates differ only in date format (and name font id) |

## Config comparison (reference vs ours)

| Item in reference config | Reference value | Ours yet | Where | Note |
|---|---|---|---|---|
| Size variants | 2.4 / 3.2 / 4 in ($29.99 / $39.99 / $64.99) | not yet | Product Base | we sell 3.15 and 3.94 only (owner 2026-11-30): $39.95, $64.95 |
| LED style | not offered (warm light in photos) | not yet | Product Base | MONOCHROME LED (warm yellow) |
| Moon phase from date | MoonPhase layer, required date | not yet | artwork | Teeinblue Moon Phases layer, location change off |
| Date under the moon | auto-filled from the moon date | not yet | artwork | Teeinblue "populate values" from Moon Phase date |
| Date format | 2 templates (MM.DD.YYYY / DD.MM.YYYY) | not yet | artwork | |
| Title "OUR MOON" | baked in background | not yet | artwork | static text layer |
| Quote | 4 presets on the live form ("The beginning of our forever", "The night we got married", "The night you & I became us", "The night you became my mom") + blank for custom | not yet | artwork | clipart category with 4 quotes + "Custom quote" |
| Custom quote | 35 characters, multi-line, shown on blank | not yet | artwork | conditional text layer |
| Name 1, Name 2 | left and right of the moon, 12 characters, required | not yet | artwork | Great Vibes |
| Children's names (our edge) | none in reference | not yet | artwork | optional line "with love from ..." under the quote, up to 4 names |
| Fonts | custom sans (date, quote), custom script (names) | not yet | artwork | Montserrat, Great Vibes (font.md DAT) |
| Engraving output | white on black JPEG 4200 x 4800 | not yet | artwork | white on transparent PNG 1500 x 1500 (Printway) |
| Listing images | 12: 9 lifestyle, "What makes it special", "Product detail", "See the size at a glance" | not yet | Gate 4 | Printway mockup TIF has size, base and material scenes |

## Build state (2026-11-30)

| Gate | Status | IDs and notes |
|---|---|---|
| 0 | DAT (`cong_chan.py 0`) | evidence in `00_cong0/` |
| 1 | config compared (table above); competitor assets in `clipart-goc/` (21 files, manifest.json) | |
| 2 | Product Base imported | Teeinblue product 389261 "Crystal Ball Night Light - MONOCHROME LED LIGHT - CN"; variants 9557612 (3.15 in, cost $18.74), 9557611 (3.94 in, $26.74); 2.36 in and engraved-base variants stay out of the campaign; print area artwork_front 1121433 (1500 x 1500) |
| 3 | artwork v1 built | artwork 1487523 (1500 x 1500, png_srgb, transparent); templates `template-511204` MM.DD.YYYY, `template-511205` DD.MM.YYYY; picker label "Choose Date Format"; layers per template: title "OUR MOON", Moon Phases (date, required), Name #1 / #2 (Great Vibes, 12 chars), date text populated from the moon ({{date.MM.dd.yyyy}} / {{date.dd.MM.yyyy}}, no_customization so the buyer never sees an input), quote picker (category 2880813, 4 quotes + "Your Custom Quote"), custom quote paragraph (35 chars, 2 lines, shown only on "Your Custom Quote"), family names line (optional, prefix "with love, ", 30 chars). Clipart folder 2880812 under 10 Evergreen. Template JSON: `build/artwork_templates_v1.json` (pre-create ids). |
| 3 (2026-12-01) | bang_ten.md signed off by owner; variants renamed "3.2 Inches (8 cm)" (9557612, $39.95) and "4 Inches (10 cm)" (9557611, $64.95); 2.36 in and engraved-base variants set unavailable | render 3 measured: content bbox x 76-1434, y 123-1325, inside the 1441 px safe circle and above y 1400. validate-artwork 0 errors. Form order checked with get-form-preview-tool |
| 3 live mockup (2026-12-01) | Printway Front scene washes out white text (white on a white-looking ball), so the live preview uses a dark scene like the reference: Nano Banana Pro edit of the Printway lit photo, empty ball on black (`build/mockup_live/gen_v2.png`, $0.09, ledger). Library 1972037, product mockup 1830625, printarea box left 317.8 top 236.3 size 328.1 (960 canvas) = 66.8% of ball width, the Printway Front-scene ratio | competitor bg/tren images NOT reused |
| 3 campaign (2026-12-01) | campaign 1127363 "MJ4U-050 Our Moon Crystal Ball Night Light", campaign product 1995177 (2 variants), artwork placement 4130785, campaign mockup 11844808. Not published | preview tools cannot resolve `{{date...}}` populate: date line must be checked on the test print file and on the storefront |
| 3 text size fix (2026-12-01, owner: "all the text too small") | Measured the reference print guide `hdsu-moi.jpg` against its circle and matched ours against the 1441 px safe circle (`build/renders/r5_sheet.jpg`). Artwork version 3532817: title Montserrat regular 136, spacing 20; moon 762 at (369, 282); names Great Vibes 112, box 320, centres x 215 / 1285; date 66, spacing 0, centre y 1100; quote box 1020 x 197 at (240, 1150); custom quote 84; family line 42 at y 1368. Moon, date and quote now within 5% of the reference; names slightly bigger than reference on purpose. Worst case (12-letter names, longest quote, family line) ends at y 1388; corners up to 10 px past the safe circle (corrected 2026-12-02, see 00_cong0/review_doc_lap.md row 3) | |
| 3 live mockup v2 (2026-12-01) | Engraving box moved from 66.8% (Printway flat Front diagram) to 80% of ball width (Printway lit lifestyle photo `tong_nho.jpg`); background cropped so the ball fills ~63% of the frame like the reference photos. Library 1972485, box left 242 top 77.8 size 476 (960 canvas), on product mockup 1830625 and campaign mockup 11844808. Side by side: `build/renders/mockup_vs_ref_r7.jpg` | |
| 3 open: date fill | `{{date.MM.dd.yyyy}}` / `{{date.dd.MM.yyyy}}` cannot be checked before launch: previews AND the test print file show the layer default (test design 163aad4e: moon 2019-06-15, date "06.10.2020"). Teeinblue resolves date formats in the storefront only. First check on the draft product page: pick a date, add to cart, read the cart value and generate the order design | |
| 3 open (old) | render-design-preview queue stuck (2 renders processing > 10 min); safe-zone measure, so_mau and Gate A side-by-side wait on it | |

## Phieu bo anh (Gate 4 image plan, 2026-12-01)

Reference listing: 12 images = 9 lifestyle + "Product Detail" + "What makes it special" + "See the size at a glance". Trending Custom is in the owner-approved group for reusing real scene photos (cong-4: "Wander, Macorner, Trending Custom"). Method per scene: AI edit erases THEIR engraving only (empty clear glass, everything else kept), then OUR real print file (test design / render with the same names and date as their photo) is composited into the ball at the measured box. Test ONE scene end to end first, owner sign-off, then the rest.

| # | Reference image (clipart-goc) | Ours (file) | Scene source | Dat? |
|---|---|---|---|---|
| 1 | live preview, empty ball `bg-1.jpg` | live mockup 11844808 (`build/anh/01_live_gold.png`, gold moon render 2026-12-02) | own scene: Printway lit photo edited to black (ledger) | done, sizes matched to reference photos |
| 2 | `1.jpg` lit ball on nightstand, Charlie / Sophia, "The night we got married" | `build/anh/02.png` | reference photo, engraving erased + ours | done (owner OK on method 2026-12-01), gold moon |
| 3 | `3.jpg` hands giving, woman surprised, Robert / Ashley | `build/anh/03.png` | reference photo | done |
| 4 | `4.jpg` couch, Robert / Ashley, "You & I became us" | `build/anh/04.png` | reference photo | done |
| 5 | `6.jpg` couple face to face, Charlie / Sophia | `build/anh/05.png` | reference photo | done |
| 6 | `7.jpg` hand on ball, ring | `build/anh/06.png` | reference photo | done |
| 7 | `8.jpg` wedding photo frame | `build/anh/07.png` | reference photo | done |
| 8 | `is0jqapqfs__4.jpg` mother and daughter frame, Karen / Sophia, "You became my mom" | `build/anh/08.png` | reference photo | done |
| 9 | `alunjxxaw9__3.jpg` daylight, Kayla / Justin | `build/anh/09.png` | reference photo | done |
| 10 | `10.jpg` "What makes it special" (3 sizes, 4 features) | `build/anh/10_special.png` | rebuilt in MJ4U style (hero = scene 05, 4 feature cards incl. family line), `design/info_mj4u_050.py` | done |
| 11 | `bnsoanhsize_030626.jpg` "See the size at a glance" (3 sizes vs balls) | `build/anh/11_size.png` | MJ4U style, true scale 100 px/in: 3.2 in vs baseball 2.9 in, 4 in vs softball 3.8 in (balls photo `design/balls_ref.png`, ledger) | done |
| 12 | `9.jpg` "Product Detail" | `build/anh/12_product_details.png` | MJ4U visual 16.0 (Cream, Playfair Display + Hanken Grotesk, Clay ruler): 3.2 in (8 cm) and 4 in (10 cm) ball, base 2.75 in (7 cm) x 0.79 in (2 cm) for 8 and 10 cm balls (Printway mockup TIF base diagram; the reference's 2.4 in is the 6 cm base), K5 crystal, warm-white USB LED; `design/pd_mj4u_050.py` | done; bang_ten updated |

Built 2026-12-01: scenes 03-09 erased with `build/xoa_canh.sh` (Nano Banana Pro, $0.09 each, ledger), composited with `build/ghep_canh.py`. Scenes 08 and 09 use full-moon dates (02.06.1993, 06.29.1988) instead of the reference's 02.21.1993 / 06.10.1988: our moon is the real phase of the date, and those two dates are near new moon / thin crescent (the reference shows a full moon for every date). Overview: `build/anh/bo_anh_12.jpg`.

Moon brightness (owner: "try a brighter moon", 2026-12-01): Teeinblue offers silver, gold, blue, red (round type) and a "transparent" type. Engrave level (luminance x alpha, lit part of the moon, mean): silver 0.49, gold 0.65, transparent 0.32 (`build/moon_test/so_sanh_mat_trang.jpg`). Set gold on both templates (artwork version 3536327). Trade-off: the live preview on the product page shows a gold-tinted moon; the engraving itself is brightness only.

Open questions for Gate A:
- Teeinblue draws the moon's dark side solid black; Printway's sample leaves it transparent. Black should engrave nothing, but confirm with Printway.
- Quote images are our own Montserrat renders, not the competitor's font (their font is a private Customall id).

Upload 2026-12-02 (owner: "keep gold, upload them and continue to gate A"): images 2-12 as JPEG q90 (`build/anh/upload/`) into the mockup library (ids 1975703-1975713), then campaign mockups 11850798-11850804, 11850806-11850809 on campaign product 1995177, positions 1-11 after the live mockup 11844808 (position 0). All 12 assigned to both variants (9557611, 9557612), mode merge. Not synced to Shopify (campaign not launched). Side-by-side sheet: `build/anh/cong_a_so_sanh.jpg`. After the independent review (00_cong0/review_doc_lap.md) images 03, 10, 11, 12 were rebuilt and swapped in place (library 1975738-1975741, same campaign mockup ids).
