---
videomd: 1
part: sound
tokens: 571
---

## Sound

- loudness -17.3 dBFS, peak -1.2 dBFS; each clip carries its own sound (background jumps 7.4dB at cuts vs 4.6dB within shots)
- Sources: Video type: music video / song (one sung track over the whole piece) → voice: native dialogue from the AI video model; music: AI-generated music (leaning, to confirm); SFX: generated with the picture by the video model (native audio)

**Voice**

- 59% of the duration; pitch about 195.1Hz (gender unclear); sung
- Source: native dialogue from the AI video model (native dialogue from the AI video model 65%, TTS voice-over 18%, human recording 18%)
  - The background sound jumps at every cut and the picture is AI video: the voice was most likely generated with the picture by the video model (e.g. Seedance / Veo / H3 native audio)
- Remake: generated with the AI video: use a video model that speaks, with the lines in the prompt

**Music**

- Tempo: 92.3 BPM (or 46.1/184.6); key F major (confidence 0.809); 96% of the duration (0.0–17.0s); section changes at 6.5s; ending: cut off hard
- Cuts vs beat: 50% of cuts land on a beat (chance: about 20%)
- Source: to confirm (AI-generated music 38%, well-known song 33%, stock library music 29%)
  - Music runs wall-to-wall and the voice is sung (sustained-pitch ratio 0.46): looks like a song with vocals / music video, so an AI song is likely (no VLM; music-video prior, down-weighted)
  - The music is hard-cut at the end (still at full level when the video stops): typical of a trimmed existing track
  - How to confirm: Check the music tag on the original Douyin / Xiaohongshu / TikTok post: a song title → existing track; "original sound - @creator" → uploaded by the creator (for music videos, usually an AI song)
  - How to confirm: Run it through Shazam / ACRCloud or another song-ID service: a hit means an existing song
- Remake: The original track leans AI-generated: regenerate with Suno or similar (capsule-cinema UniversalMusicGenerationTool) matching style / BPM / key; for an MV, rewrite the lyrics for the new content too

**Sound effects** (0)

- No effects added in the edit were found

- Separated stems: `stems/original.wav` (original), `stems/vocals.wav` (dry voice), `stems/music.wav` (music + ambience), `stems/effects.wav` (effects track)
<!--stems-->
