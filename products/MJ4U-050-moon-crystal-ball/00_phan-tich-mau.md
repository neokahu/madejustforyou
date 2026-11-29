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

## Config comparison (reference vs ours)

| Item in reference config | Reference value | Ours yet | Where | Note |
|---|---|---|---|---|
| Size variants | 2.4 / 3.2 / 4 in | not yet | Product Base | Printway 2.36 / 3.15 / 3.94 |
| Moon phase from date | MoonPhase layer, date field | not yet | artwork | Teeinblue Moon Phases layer |
| Date format | 2 options (MM.DD.YYYY / DD.MM.YYYY) | not yet | artwork | |
| Quote | 4 presets + custom ("The beginning of our forever", "The night we got married", "The night you & I became us", "The night you became my mom") | not yet | artwork | quote images are PNG in reference |
| Name 1, Name 2 | text, 12 characters, defaults Charlie / Sophia | not yet | artwork | |
| Children's names (our edge) | none in reference | not yet | artwork | new, up to 4 |
| Fonts, colors, positions | in config | not yet | artwork | measure with so_mau.py |
| Background / top overlay images | `bg.png`, `tren.png`, `00-trong.png` | not yet | artwork | download to `clipart-goc/` |
| Listing images | count not yet read | not yet | Gate 4 | |
