# PFN-COUPLE-C0 · ad copy (role 04, O3)

Method: `research/reference/meta-ad-copy-method-2026-12.md` (owner adopted 2026-12-05). Facts only from `BRIEF.md` F1-F6. Third person about the characters; nothing about the viewer. Counts checked with a script (characters include line breaks).
Concept-round rule: headline, description and button are the same in both ads; only the primary text follows its own hook. No price, offer, shipping time, packaging or review claim.

## Arm A (H03, photo becomes the figure)

```json
"primary_text": [
  "Their first date, now about 12 cm tall.",
  "",
  "He had the pier photo from their first date made into a couple figurine, then stood it next to the frame on Valentine's.",
  "",
  "Made from any photo, both on one base, with a hand-painted look."
]
```
- Line 1: 39 characters, works alone (F3). Product word "figurine" and the personal detail ("photo from their first date") inside the first 125 characters. Total 227 characters.
- Facts: F3 (about 12 cm), F1 (made from a photo), F5 (both on one base), F2 (hand-painted look).

## Arm B (H02, her reaction, control)

```json
"primary_text": [
  "She had to look twice to see who it was.",
  "",
  "For Valentine's, he had the photo from their first date made into a couple figurine: his arm around her, her hand on his chest.",
  "",
  "Made from any photo, both on one base, with a hand-painted look."
]
```
- Line 1: 40 characters, works alone. "figurine" and "the photo from their first date" inside the first 125 (changed after council edits so no caption phrase repeats). Total 235 characters.
- Facts: F1, F4/F5 (the pose kept from the photo: who holds whom), F5 (one base), F2 (hand-painted look).

## Shared (both ads)

| Element | Text | Length | Facts |
|---|---|---|---|
| Headline | Couple figure from a photo | 26 / 27 | F1, F5 |
| Description | Resin, hand-painted look | 24 / 25 | F2 |
| Button | Shop Now | - | F6 |

## Checklist (method C3)

1. Line 1 ≤40 and stands alone: A 39, B 40. PASS
2. Product word and personal detail in the first 125: both. PASS
3. Total ≤300 (target 120-250): A 227, B 235. PASS
4. No bullets, no emoji, one fact line, no link. PASS
5. Headline ≤27, description ≤25, neither empty. PASS
6. No "you/your" next to an attribute; no question to the viewer; no relationship-status line. PASS
7. Facts only from F1-F6. "Resin" is F2 (cold-cast resin). "Hand-painted look", never "hand-painted" or "handmade". No price, timing, box or review. PASS
8. Line 1, headline and caption card 1 do not repeat each other; no caption is repeated word for word anywhere in the copy. PASS
9. Pronouns match the cast on screen (he = the boyfriend, she/her = the girlfriend). PASS
10-11. Advantage+ opt-out and Reels overlay preview: upload step (07/producer), not 04.

Note: `primary_text` goes into `products/<id>/ads/ad-content.json` at the upload step, which needs the owner's yes on the full upload plan first.
