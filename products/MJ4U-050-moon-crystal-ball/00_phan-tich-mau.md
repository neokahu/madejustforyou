# 00 Analysis of the reference: MJ4U-050 moon crystal ball

Built with the team flow `mj4u-setup:mj4u-teeinblue-recreate` (0.36.0). Started 2026-11-30.
Folder deviation: this repo keeps products in `products/<ID>-<slug>/`, not the team's `07-justmade4u/products/_clone-test/`; same files, same names.

## Times
- Start: 2026-11-30
- Sent to Gate A: -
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
| 3 open | render-design-preview queue stuck (2 renders processing > 10 min); safe-zone measure, so_mau and Gate A side-by-side wait on it | |

Open questions for Gate A:
- Teeinblue draws the moon's dark side solid black; Printway's sample leaves it transparent. Black should engrave nothing, but confirm with Printway.
- Quote images are our own Montserrat renders, not the competitor's font (their font is a private Customall id).
