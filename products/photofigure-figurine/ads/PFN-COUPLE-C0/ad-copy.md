**v2 (owner feedback 2026-12-22), replaces v1** (v1 kept in `_v1-superseded/ad-copy.md`).

# PFN-COUPLE-C0 · ad copy v2 (role 04, O3)

Method: `research/reference/meta-ad-copy-method-2026-12.md` (owner adopted 2026-12-05). Facts only from `BRIEF.md` F1-F6. Third person about the characters; nothing about the viewer. Counts checked with a script (characters include line breaks).
Concept-round rule: headline, description and button are the same in both ads; only the primary text follows its own hook. No price, offer, shipping time, packaging or review claim; nothing says or implies the gift box ships with the order.

## Arm A (H42, her moved face)

```json
"primary_text": [
  "He hoped for that look. He got it.",
  "",
  "For Valentine's, he had their first-date photo from the pier made into a couple figurine. Up close, she knew who it was.",
  "",
  "Made from any photo, both on one base, with a hand-painted look."
]
```
- Line 1: 34 characters, works alone. "figurine" ends at character 124 and "first-date photo" sits inside the first 125. Total 222 characters, 3 blocks.
- Facts: F1 (made from a photo), F4 (she knew who it was = likeness), F5 (both on one base), F2 (hand-painted look).

## Arm B (H46, the hand-over, control)

```json
"primary_text": [
  "He wasn't sure she'd recognize them.",
  "",
  "For Valentine's, he had their first-date photo made into a couple figurine: his arm around her, her hand on his chest.",
  "",
  "Made from any photo, both on one base, with a hand-painted look."
]
```
- Line 1: 36 characters, works alone (a statement about him, not a question to the viewer). "figurine" and "first-date photo" inside the first 125. Total 222 characters, 3 blocks.
- Facts: F1, F5 (the pose kept from the photo: who holds whom; one base), F2 (hand-painted look).

## Shared (both ads)

| Element | Text | Length | Facts |
|---|---|---|---|
| Headline | Couple figure from a photo | 26 / 27 | F1, F5 |
| Description | Resin, hand-painted look | 24 / 25 | F2 |
| Button | Shop Now | - | F6 |

## Checklist (method C3)

1. Line 1 ≤40 and stands alone: A 34, B 36. PASS
2. Product word and personal detail (their first-date photo) in the first 125: both. PASS
3. Total ≤300 (target 120-250): A 222, B 222. PASS
4. No bullets, no emoji, one fact line, no link. PASS
5. Headline ≤27, description ≤25, neither empty. PASS
6. No "you/your" next to an attribute; no question to the viewer; no relationship-status line. PASS
7. Facts only from F1-F6. "Resin" is F2 (cold-cast resin). "Hand-painted look", never "hand-painted" or "handmade". No price, timing, box or review. PASS
8. Line 1, headline and caption cards do not repeat each other word for word (B line 1 shares one word, "recognize", with hook B; not a repeat). PASS
9. Pronouns match the cast on screen (he = the boyfriend, she/her = the girlfriend). PASS
10-11. Advantage+ opt-out and Reels overlay preview: upload step (07/producer), not 04.

Note: `primary_text` goes into `products/<id>/ads/ad-content.json` at the upload step, which needs the owner's yes on the full upload plan first.
