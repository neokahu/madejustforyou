---
videomd: 1
part: packaging
tokens: 394
---

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- 5 subtitle lines (bottom, up to 2 rows): black text, line height 3.5%; entrance: hard in×4
- text label ×1: "asked me to tu"
- Exports: `packaging/subtitles.srt`, `packaging/overlays.ass`, `packaging/timeline.json` (SRT is the subtitle timeline; ASS carries colour, outline, position and entrance animation, swap in the original font; timeline.json is the full timeline)

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–2.80s | subtitle | I could barely hold back tears ⏎ making  | black text, line height 3.4% (about 65px) | hard out | — |
| 2.90–5.40s | subtitle | Her husband and dog were ⏎ killed in a c | black text, line height 3.3% (about 64px) | hard in / hard out | — |
| 8.00–10.60s | text label | asked me to turn it into a | black text, line height 3.0% (about 57px) | hard out | — |
| 11.30–13.50s | subtitle | When she saw it... | black text, line height 4.0% (about 76px) | hard in / hard out | — |
| 13.50–16.40s | subtitle | If you'd like a custom figurine to ⏎ pre | black text, line height 3.5% (about 68px) | hard in / hard out | — |
| 16.40–17.80s | subtitle | check the link in my bio | black text, white box, line height 3.8% (about 72px) | hard in | — |

Remake: burn subtitles and styled text in with `packaging/overlays.ass` (ffmpeg -vf ass=overlays.ass), or rebuild them from timeline.json in CapCut / Remotion; stickers and GIFs need matching assets (meme / GIF libraries), crops are under packaging/.
