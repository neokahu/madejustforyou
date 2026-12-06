# Gate 3: print layout (started 2026-12-07)

## Competitor geometry (measured, not guessed)
- BuildYou print template 68a2b14c69b50a03e45b145b (layers PIC 1, QUOTE, NAME, YEAR; background image 37066952 = flat sign, 1.3 in slots). Preview templates 6abb2731 have 3 layout groups (show_layout 1/2/3 = hole 1.3/2/3 in) on scene backgrounds 8c4a / db0b / 0cf5. JSON saved in clipart-goc/tpl_*.json.
- Mapping 800 preview -> 2740 print, from the slot centres on 37066952 (slots x 140-172 / 613-643, y 544-623) vs our 1.3 in template slots (x 283-436 / 2303-2456, y 1972-2338): x_print = 4.28 * x - 308, y_print = 4.28 * y - 342, size * 4.28. (Derived; the mockup slot bevel makes height approximate.)
- Competitor print layout in our 2740 px space (from template 68a2b14c):
  - PIC 1: x 327-1309, y 265-1794 (982 x 1529), cover fit
  - QUOTE: x 1373-2564, y 77-1268 (1191 sq, PNG has transparent padding)
  - NAME: box x 1413-2498, y 1310-1567
  - YEAR: box x 1510-2346, y 1636-1893
- Background (printed, part of the design): dark brown horizontal wood planks, thin white rectangle around the photo, white paw under the quote, white script "in loving memory" between name and year (see clipart-goc/anh-mau/AH590-HAL1990-Mockup-Default.jpg).

## Blocker found
The competitor's wood background only exists at 800 px (scene previews). At 23 cm that prints at about 80 dpi. We need our own 2740 px background: wood plank texture + white photo border + paw + "in loving memory". Options in the owner question (2026-12-07).

## Slot check for our two bases
Both slots sit in the bottom corners below y ~1879 (2 in) / 1972 (1.3 in); the competitor layout keeps everything above y 1894, so one layout fits 1.3 in and 2 in. (3 in slot starts at y 1598: will need the shorter layout 3 later, as the competitor does.)
