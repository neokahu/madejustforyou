# Kiem font

**Ket qua: DAT**

## Spectral SC Medium (00_cong0/fonts/SpectralSC-Medium.ttf)

- ASCII (bat buoc): DAT
- Latin-1 co dau (bat buoc): DAT
- Tieng Viet (bat buoc): DAT
- Dong Au / Latin mo rong A: DAT
- Dau cau thuong gap: DAT

Goi y font_character_config.allow: digits, latinBasic, latinExtended=true, punctuation, nonLatin=false, commonSymbols=false, miscSymbols=false; whitespace allowed + allowLeadingTrailing + allowMultiple deu true (khong chan dau cach, luat chung 18/11/2026).

## Font choice notes (2026-12-03)

- Competitor (Wander Prints, BuildYou) uses **Adorn Roman** (Laura Worthington, paid license) for NAME and YEAR, white, uppercase name, centered. File kept at `clipart-goc/buildyou/AdornRoman.ttf` for reference only.
- Adorn Roman fails the check (no Vietnamese, missing 7 Eastern European letters) and needs a license, so it is not used.
- Candidates tested, all free Google Fonts: Alegreya SC (DAT, old-style numbers), Cinzel (THIEU Vietnamese), Cormorant SC (DAT, old-style numbers), Marcellus SC (THIEU Vietnamese), **Spectral SC (DAT, lining numbers)**.
- Chosen: **Spectral SC Medium** for name and year. Closest look to Adorn Roman among the fonts that pass, and its years read as full-height numbers like the competitor's. In Teeinblue's Google font list (id 988, weight 500).
- The quote designs are images in the competitor's setup (7 cliparts with a script + roman pair). Their fonts are chosen when the quote images are rebuilt at Gate 3.
