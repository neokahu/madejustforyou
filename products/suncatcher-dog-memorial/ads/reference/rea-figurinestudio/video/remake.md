---
videomd: 1
part: remake
tokens: 1852
---

## Remake plan

### Step by step

This is a AI music video. Do the steps in this order; the detail for each is in the matching subsection below. 44% of the time is a talking head; its steps are included.

1. **Write the content**: write yours in the same 5 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage) needs the original files, listed under “What to prepare”; one reference image per character, the same one in every shot: the man (deceased husband), the dog, the widow, the maker
3. **AI shots**: 2 shots (10 s) to make with a video model. Pick the model first: tell the agent which one and it plans the stretches, inputs and prompts for it (`rea-video plan <folder> --model <model>`)
4. **Shoot**: 2 scenes, shoot each scene in one go; phone held vertical, mostly medium close-up; light: backlit / background brighter than subject — the background (window, sky, bright wall) is brighter than the subject, which relies on bounce or exposure compensation, sit with your back to the window, with a bounce board / fill light at the camera to lift the face; grade: natural (close to the original colours) (setups under “Shoot”)
5. **Edit**: follow the order and lengths in the shot list; the original has 5 shots at 3.6s each; 1 transitions under “Edit”
6. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
7. **Music**: find a track at the same tempo and mood (source: to confirm, about 92 BPM, F major)
8. **Put it together and compare**: hand the shots you made to the agent; `rea-video remake` places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**2 AI video shots → 2 generation units, 2 Seedance 2.0 calls; live action 3 shots → 2 scenes, 2 camera setups**

### Generation units

- Grouping: consecutive shots share a call where they fit, ≤15s per call; a long stretch is cut at a scene change first
- Inputs: the source stretch, subtitles erased, is the reference video; the model follows its shots, camera and pacing
- Audio: the model can generate action sound effects and ambience along with the picture; the voice was recorded by a person: record it separately and mix it in rather than having the video model speak, so copy and timing stay editable
- Packaging: the text label, subtitle on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

| Unit | Shots | Time | Length | Feed | Prompt |
|---|---|---|---|---|---|
| G1 | #2 | 5.4–11.2s | 5.8s | reference video | draft |
| G2 | #5 | 13.7–17.8s | 4.1s | reference video | draft |

**G1 · shots #2 · 5.8s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 5.4–11.2s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), neutral (about 5000K), background sharp. No subtitles, captions or watermarks in the picture.
Close-up: gloved hand paints skin tone on the figurine nose with a fine brush; ring light and statues behind. Caption: "She brought me this photo and asked me to turn it into a figurine—so her family could always stay with her".
```

**G2 · shots #5 · 4.1s · remix of the source**

| Input | Needed | From | Why |
|---|---|---|---|
| text prompt | yes | see the prompt below | final version in this model's format (remake/prompts.json) |
| reference video | yes | `@视频1` source 13.7–17.8s (subtitles and stickers erased) | the model copies its cuts, camera and action and makes the stretch in one go |

Draft prompt (generic; rewrite it in Seedance 2.0's format into remake/prompts.json before generating):

```text
@视频1 is the source: follow its shots (count, length, size, camera, movement, action and cutting rhythm) and change only what is written below. Vertical 9:16; soft frontal light (flat light), soft light (almost no lit / shadow edge), neutral (about 5000K), background sharp. No subtitles, captions or watermarks in the picture.
Final reveal: the finished figurine (man crouching, dog licking his chin) beside the original photo in an acrylic frame, workshop shelf with statues behind. Captions: "If you'd like a custom figurine to preserve a memory" then "check the link in my bio".
```

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #1 (5.41s on screen); Workshop. Black-gloved hand lifts a hyperrealistic full-colour figurine of a smiling man being licked by his dog out of a tub of water; wet sheen on the shirt. White rounded caption box: "I could barely hold back tears making this one", then "Her husband and dog were killed in a car accident".
- Lighting: backlit / background brighter than subject, key light frame right, three-quarter front, neutral (about 5000K)
- Setup medium close-up · moving camera (gimbal / handheld pan) · pan / track: shots #1, 5.41s on screen, shoot about 7.4s

**S2**: shots #3, #4 (2.47s on screen); Blonde woman on a grey sofa looks down at the opened gift in her lap, touches her face, visibly emotional. Big caption card "When she saw it..." pops in centre with a soft chime.
- Lighting: backlit / background brighter than subject, key light frontal, cool (daylight / cool-white LED)
- Setup medium shot · moving camera (gimbal / handheld pan) · pan / track: shots #3, #4, 2.47s on screen, shoot about 6.5s

### Real material in the picture (the original files are needed)

3 shots, 7.87s (44%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #1, #3, #4, 7.9s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #3 | widow | grief and being move (strong) | eyes down, tearful | hand to face, hunched over the gift | — | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
