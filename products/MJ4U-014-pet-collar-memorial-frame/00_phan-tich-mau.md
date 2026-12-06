# MJ4U-014 competitor config, dựng lại theo mẫu tham khảo (2026-12-03)

Start: 2026-12-02. Sent to Gate A: not yet. Launch: not yet. Fix rounds after Launch: 0.

Competitor: Wander Prints, Shopify product 9902440186139, personalizer BuildYou (config `clipart-goc/campaign_raw.json`, copy at `00_cong0/cau_hinh_mau.json`; all images and the font in `clipart-goc/buildyou/`). Price $35.95 for every hole size.

| Item in competitor config | Competitor value | Ours yet | Where on our side | Notes |
|---|---|---|---|---|
| Variant "Hole Size" | 0.6x1.3in, 0.6x2in, 0.6x3in (one Shopify option, all $35.95) | no | Teeinblue campaign, Printbelle only: UPMSV2-Dark Gray Frame (1.3 in), UBPMS-Dark Gray Frame (2 in), UBPMSV2-Dark Gray Frame (3 in, later) | owner 2026-12-07: start 1.3 + 2 in now |
| Hole size switches layout | `show_layout` 1/2/3 + `pick_clip_art` on layer 6 "Base" (3 background JPEGs, one per slot size) | no | one artwork per base, same 2740 px layout | backgrounds = brown plank wood, frame dark gray |
| Preview background | 800x800 wood plank scene with "in loving memory" + paw (clip-arts 8c4a.., db0b.., 0cf5..) | no | Gate 4 images | |
| Layer PIC 1 | custom photo, left, about 139,128 245x366 (of 800), cover fit, no cutout, no remove bg | no | photo layer | height shrinks to 294 on the 3 in layout |
| Layer QUOTE | clip-art, 7 quote images (white script + roman text), right top 399,80 298x298 | no | clipart category, rebuild quote images | default "You Were My Favorite Hello And My Hardest Goodbye" |
| Quote list order | Favorite Hello / Best Friends Are Never Forgotten / Best Friends Come Into Our Lives... / Friends Live Forever... / I Loved You Your Whole Life / If Love Alone Could Have Kept You Here / We Loved You Your Whole Life... | no | dropdown (text) | competitor form type "dropdown" |
| Layer NAME | text, Adorn Roman, white, UPPERCASE, centered, about 47 px of 800, max 15 chars, required | no | text layer, Spectral SC Medium | font swap, font.md |
| Layer YEAR | text, Adorn Roman, white, centered, max 4 chars, required (single year field) | no | text layer | brief planned "years"; competitor only has one 4-digit field |
| Form order | Hole Size, Choose Quote, Upload Your Photo, Custom Name, Custom Year | no | form | |
| Photo picker | required, cutoutpro, enableCutFace false, enableRemoveBg false | no | upload layer | |
| Collar | not printed; customer inserts their own collar | n/a | listing text | |
| Brief extra: family names (up to 6) | not in competitor | decide | | product.md planned it; competitor has no such field. Ask owner at Gate A |
