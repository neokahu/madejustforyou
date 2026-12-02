# Independent review before Gate A (MJ4U-050, 2026-12-02)

Reviewer: a fresh general-purpose agent with no build context (references/review-doc-lap.md). Its cong_chan A run: `Cong A: DAT`.
Each row is the reviewer's finding, then what the main session did.

| # | Level | Finding (short) | Action |
|---|---|---|---|
| 1 | red | Print files carry colour (gold moon), printer sample is grayscale | OPEN, owner kept gold 2026-12-02. Ask Printway before launch: do they engrave from a colour PNG by brightness, or need grayscale? If grayscale only, fall back to silver |
| 2 | red | Moon dark side is opaque black, printer sample leaves it transparent | OPEN, same Printway question (already in open questions). Black engraves nothing on a brightness laser |
| 3 | red | Worst case breaks the 1441 px safe circle | Measured: 164 px over, max radius 730.4 vs 720.5 (under 10 px, ~0.9 mm), at 4 corners only: title "N" top-right (x1107 y124), quote line ends (x347/1165, y1339-1351), family line ends (y1387-1393). Docs corrected. Owner choice: accept, or shrink title/quote/family boxes ~2% |
| 4 | yellow | y 1400 hidden line is judged by eye | Accepted; nothing sits below 1393 |
| 5 | yellow | No min stroke from printer; script names have 1 px hairlines | Add to the Printway question |
| 6 | red | Live mockup is an edited Printway photo, not printer PSD layers | Known decision since Gate 3 (Printway gives no layered mockup for this item, mockup_nha_in.md); sizes matched to reference photos. Kept |
| 7 | red | Live preview shows gold moon and a dark disc for the dark side | Teeinblue mockup layers have no blend mode, so the disc cannot be hidden in the preview. It comes from the moon layer. Kept, told owner |
| 8 | red | Date line from moon date never seen working | OPEN, checked on the storefront after draft launch (Gate B list) |
| 9-11 | yellow | so_mau accepted rows miss curve/tilt notes; run on version 3533131; family line y 1376 vs 1368 | Gold moon changed colour only (no geometry). Curve/tilt rows are font differences (Great Vibes vs their script). Family line: current value is the one in the artwork, recheck at re-run |
| 12-16 | yellow | Comparison table lacks compare-at price, stroke, per-variant moon style, mockup per size, customCss/SKU rows | Compare-at price goes to Gate B pricing. The rest are not used by our build (one moon style for both sizes, all images on both sizes) |
| 17 | yellow | Lifestyle count 8 vs 9 | Reference image 1 (bg-1) is the live-preview slot; 12 images on both sides |
| 18 | red | Image 03: text clipped and faint | FIXED: scene re-erased keeping the clear glass ($0.09), print scaled 0.78 to the reference box. Campaign mockup 11850799 updated |
| 19-20 | yellow | Live date 06.10.2020 vs images 10.06.2020; live gold vs images white | Images copy the reference couples' dates; white is how gold engraves. Kept |
| 21-22 | yellow | Images 11/12: ball not to scale against the 2.75 in base | FIXED: the Printway photo's ball is 0.95 x its base, ours must be 1.145 x. New factor F8 in pd_mj4u_050.py; 11 and 12 rebuilt, campaign mockups 11850808/11850809 updated |
| 23 | yellow | Image 10 cards crop text into fragments | FIXED: crops on the moon, names and base; mockup 11850807 updated |
| 24 | yellow | so_form on a stand-in JSON | OPEN, re-run on the storefront JSON after draft launch |
| 25 | yellow | bang_ten images section lists 11/12 only | Images 1-10 show no option names (only buyer text), so not listed |

**Owner decisions 2026-12-02** ("accept the overflow, keep the disc, continue to gate 5"): row 3 overflow accepted as is; row 7 dark disc in the live preview kept; Gate A passed, go to Gate 5 listing. Row 1/2/5 Printway question still open before launch.

**2026-12-02, owner bug on the campaign preview:** "Your Custom Quote" showed no text box and there was no date box. Cause: form order put the quote dropdown before the date-format picker and its custom-quote box after it, and fields after the picker stay hidden until a format is picked. Fix: artwork 1487523 version 3543211, positions = quote, custom quote, date format, date, names, family line (both templates). The picker cannot go first (Teeinblue validator: default template needs "template-layer" at index 1 or later). Checked in the portal preview like a buyer: custom box shows at once; typed quote kept after switching to DD.MM.YYYY; date 02/14/2019 changed the moon and printed 14.02.2019. Row 8 (date line never seen working) now CLOSED in the preview; recheck on the storefront after Launch.

**2026-12-02, quote limit:** owner keeps 35 characters (pending Printway's minimum text size; measured worst case 1.7 mm cap height on 8 cm). Limit now shown on the form: hint "Up to 35 characters on 2 lines. Put spaces between words so your quote fits nicely." (artwork version 3543267, both templates), plus the box's 0/35 counter and the Description bullet "write your own (35 characters, up to 2 lines)".
