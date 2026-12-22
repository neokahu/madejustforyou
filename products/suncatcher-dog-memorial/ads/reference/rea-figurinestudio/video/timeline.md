---
videomd: 1
part: timeline
shots: 5
tokens: 570
---

# Timeline

One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
`story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).

```videomd-timeline
#01 0.0-5.4 | story grab attention, Odd, intriguing image (a lifelik… | seen Workshop. Black-gloved hand lifts a hyperrealistic full-colo… | camera smooth move | overlay subtitle | made~ live action 64% · runner-up AI-generated video 26% | material~ the user's real material: live footage | remake reshoot · S1
#02 5.4-11.2 | story set the scene, Process proof: the hand-painted d… | seen Close-up: gloved hand paints skin tone on the figurine nose … | camera smooth move | overlay subtitle, text | made~ AI-generated video 82% · runner-up AI avatar (talking head) 8% | material~ AI-generated | remake AI generation · G1 | flag disputed
#03 11.2-12.9 | story The reaction payoff: the widow sees the figurine… | seen Blonde woman on a grey sofa looks down at the opened gift in… | act grief and being move (strong) · eyes dow… | camera smooth move | overlay text | made~ live action 72% · runner-up AI-generated video 17% | material~ the user's real material: live footage | remake reshoot · S2
#04 12.9-13.7 | story Lingers on the reaction while the CTA starts. | seen Same woman, still looking down at the gift, hands holding it… | camera smooth move | transition jump cut | overlay subtitle | made~ live action 72% · runner-up AI-generated video 17% | material~ the user's real material: live footage | remake reshoot · S2
#05 13.7-17.8 | story call to action, Side-by-side proof that the figu… | seen Final reveal: the finished figurine (man crouching, dog lick… | camera smooth move | overlay subtitle | made~ AI-generated video 82% · runner-up AI avatar (talking head) 8% | material~ AI-generated | remake AI generation · G2 | flag disputed
```
