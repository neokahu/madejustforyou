---
videomd: 1
name: figurinestudio-7643102173273902350
description: 'Made with (inferred): AI-generated video 56%, live action 44%'
source:
  file: figurinestudio-7643102173273902350.mp4
  sha256: e3d2d1e310451b9c08d88c07f19a19792c87600ff428e369aeeb49673832028d
  duration: 17.784
  size: 1080x1920
  fps: 29.914
  aspect: '9:16'
shots: 5
lang: en
made_mix:
  ai_video: 0.5572
  live_action: 0.4428
confidence: 0.752
readers:
- tools
- agent
open_questions: 4
generator:
  name: rea-video
  version: 0.1.0
---

# figurinestudio-7643102173273902350.mp4

**Verdict** (inferred): Mixed production: AI-generated video 56% + live action 44%; overlays: text labels, subtitles (composited in code / an editor); real material used: live footage (7.9s); audio: voice + music 92.3BPM (to confirm, leaning AI-generated music); packaging: 5 subtitle lines, text labels ×1
**Narrative**: #01 grab attention → #02 set the scene → #03 The reaction pay… → #04 Lingers on the r… → #05 call to action
**Made with** (inferred, by duration): AI-generated video 56%, live action 44%
**Remake**: 2 AI video shots → 2 generation units, 2 Seedance 2.0 calls; live action 3 shots → 2 scenes, 2 camera setups
**Real material to collect**: 3 shots (44% of the duration), list in `video/remake.md`

## Next steps

- Remake: `rea-video remake <this dir>` does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation run `rea-video remake-plan` + `remake-run --dry-run` (paid: ask the user first)

## Open questions

- Shot #2 (5.4–11.2s): Tools say AI-generated video, the image review says live action; on the AI / live-action axis the fusion follows the tools (eval-calibrated…
- Shot #5 (13.7–17.8s): Tools say AI-generated video, the image review says live action; on the AI / live-action axis the fusion follows the tools (eval-calibrate…
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were found on the separ…
- music source to confirm: most likely AI-generated music (38%); how to check is under “Sound”

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 584 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/content.md | 259 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 92 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 582 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 374 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 714 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 407 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 1864 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 602 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 28395 | Full raw data · for programs; a model rarely needs it
shots/ | - | contact sheet, first and last frame of each shot · checking by eye
storyboard.jpg | - | storyboard of the whole video · the whole video at a glance
stems/ | - | voice, music and effects stems · listening, remaking the sound
sfx/ | - | a clip of each sound effect · finding matching effects
packaging/ | - | subtitle files, packaging timeline, sticker frames · remaking subtitles and packaging
audio.png | - | waveform and beat chart · seeing the rhythm
```

## How to read

- One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
- `story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
- Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).
- What is “seen” can be checked against the frames; what is “inferred” is the tools' and image readers' judgement, with the basis in each shot file. When they disagree, trust the frames.
