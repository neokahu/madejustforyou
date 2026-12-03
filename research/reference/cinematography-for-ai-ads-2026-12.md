# Cinematography for AI emotional ads: light, shots, moves, transitions (2026-12)

Scope: MJ4U emotional gift and dog-memorial ads, 9:16, 25-35 s, 8-9 AI-generated shots of 2-5 s, captions and music, no VO.
Why this exists: owner, 2026-12-03: "Did you include lighting? Lighting makes people look more realistic. Also camera moves: different camera angles, different camera pans... a bunch of techniques that make video look more dramatic, not just a slight zoom-in; it makes no impact. Also research transition techniques. Camera changes relate closely to transition technique."
Relation to other docs: `camera-and-transitions-2026-12.md` holds the earlier "which shots move" rules (3-4 moving shots of 9, hard cut default, the "Never" list). This doc is the fuller rulebook. Where they differ, this doc wins on lighting, angles and move choice; that doc still wins on move counts per ad and edit-push resolution limits.
Labels: **[E]** evidence (documented, official, measured, or our own test). **[J]** judgement (practitioner opinion or reasoning). Sources are in Part 2.

Prompt method still applies: one camera move per shot, 20-50 words for i2v, never re-describe the product, named light sources stay off-screen (`seedance-prompt-method.md`, `image-to-video-prompt-method.md`, `05-visual-director.md` c12). Move IDs come from `node ~/.claude/skills/motion-prompt/scripts/motion-prompt.mjs get <id>`.

---

# PART 1. PRACTICAL RULEBOOK

## 1.1 The ten rules

1. **Light first, then camera.** Flat, frontal, sourceless light is the main reason AI people look fake. Every frame prompt names one motivated source, its side, its quality (soft or hard) and its colour. "Cinematic lighting" alone does nothing useful. [E: Kling blog, videoai.me, prompt-architects, vicsee]
2. **Fix the light in the start frame, not in the video prompt.** In image-to-video the start frame already carries the light. The video prompt may only describe light that *moves* (sun shifting, a flare, light brightening on a face). If the frame is flat, regenerate the frame. [J, built on the i2v "describe only what moves" rule, E: BytePlus guide]
3. **Two sources, at most three.** Key plus rim, or key plus soft fill. More sources read as a lit set and confuse the model. [E: videoai.me; J]
4. **Side or three-quarter key, never flat front.** Side light gives depth; front light flattens. Backlight or rim separates the person from the room and reads as warmth. [E: Kling blog, aiprocinematography]
5. **Contrast ratio follows the beat.** Grief and memory: 4:1 to 8:1, lower key, deeper shadow side. Joy, reunion, gift: about 2:1, brighter, warm, soft. [E: fiveable, tijusacademy; J for mapping to our beats]
6. **Warm inside, cool outside.** A warm interior key against cooler daylight or blue-hour windows is the cheapest way to make a frame feel like home and like a film. Keep it to two temperatures. [J, E: videoai.me "pick a temperature", motion-prompt #104 Blue hour]
7. **The angle carries the feeling, the move only amplifies it.** Change angles between shots (over-the-shoulder, low, high, profile, insert) before adding moves. A new angle at the cut is more "dramatic" than a 10% push. [J, E: grasp.study, shortfilmcentral]
8. **One strong move per moving shot, and pick it by function.** Push-in = realisation or joy arriving. Arc = celebration, seeing someone anew. Pull-back = release or reveal of the family. Crane/pedestal up = uplift at the end. Parallax past a foreground object = depth and "we are in the room". A plain crop zoom is the weakest move; use it only on stills and close product shots. [E: grasp.study, spielcreative, clapboard; J]
9. **Design the cut with the camera.** The way shot A ends (moving, looking, occluding) decides how shot B begins. Cut on action, cut on eyeline, carry a move direction across the cut, or let a foreground object wipe the frame. Plan the pair, not the single shot. [E: loopdesk, iosur, veo3ai]
10. **Transitions are made in the edit, not in the prompt.** Generate two clean clips with handles, then cut, dissolve, wipe or flare in ffmpeg. First+last-frame generation is for in-shot moves between two approved frames, not for flashy scene changes. [E: iosur "easier to control as two clips"; own rule seedance-prompt-method "Transitions belong in the edit"]

## 1.2 Beat decision table

Sizes: ECU extreme close-up, CU close-up, MCU medium close-up (chest up), MS medium (waist up), MWS medium wide, WS wide. "Lighting" names a setup from 1.3.

| Beat | Shot size + angle | Move (motion-prompt ID) | Lighting setup | Transition in / out |
|---|---|---|---|---|
| **Hook / curiosity** (0-2 s) | Insert or CU of a hand, object or face part; slightly low or OTS so something is half hidden | Push-through foreground (#027 past a soft foreground edge) or slow Tracking #029; must move from frame 1 | L3 golden window or L5 practical lamp; strong shape, high contrast | In: frame 1. Out: hard cut on action by 1.5-2.5 s |
| **Stakes / grief / absence** (empty bed, lead on hook, old photo) | WS or MWS, high angle #178 (small, alone), or profile; lots of negative space | Locked-off #175, or a very slow drift ≤4%. Stillness is the point | L1 grief: single soft side window, 6:1 to 8:1, cool daylight, no fill, haze in the beam | In: hard cut. Out: L-cut #048 (room tone or music tail) |
| **Memory / flashback** | MS or CU, eye level, shallow focus | Handheld #034 light (home-video feel) or locked; slow motion #037 allowed once | L2 memory: backlit #097, overexposed window, warm haze, low contrast, lifted blacks | Cross dissolve #044 or white wash in/out (the ad's one dissolve), 0.4-0.8 s |
| **Nervous hope** (giver waiting, box handed over) | MCU of giver, OTS #180 from the receiver; or two-shot profile | Locked, or very slow push 4-6% | L4 soft key 3:1 from window side, warm practical behind | In: eyeline cut (giver looks, cut to receiver). Out: cut on action (hands meet) |
| **Unwrap / reveal surprise** | Insert ECU on hands and paper (#185), then CU face | Insert: locked or tiny tilt down #026. Face: push-in #027 | Same key as the room; let a spec highlight catch the panel edge | Cut on action mid-pull of the paper; then eyeline POV -> reaction |
| **Joy / laughter peak** | MS to MCU, eye level or slightly low #177 (he grows); OTS from a grandchild | Arc #030 15-20° or OTS push-through #027 with parallax; never only a crop zoom | L4 warm joy: low sun key camera-side window, 2:1, warm rim on hair, catchlights | In: J-cut #047 (laugh starts 0.3 s early) or eyeline. Out: cut on action or L-cut of the laugh |
| **Tearful warmth** (quiet after the laugh, hand on heart) | CU, eye level, profile or 3/4; shallow focus | Locked or very slow push 5-8%; rack focus #033 only via a cut | L6 soft 3:1, warm key, catchlights, a little haze | In: hard cut. Out: hold 6-12 frames past the beat, then cut |
| **Reunion / hug** | MWS two-shot or three-shot, eye level; or OTS into the embrace | Slow pull-back (reverse #027) reveal of the family, or slow arc #030 | L4 or L3, backlight rim #098 to separate bodies, warm | In: J-cut music swell 0.5-0.7 s early. Out: longest hold, then cut or fade |
| **Product hero** (panel hung, light through it) | MCU/CU of the panel in the window, eye level; or low angle looking up into the light | Locked, light moves; or edit push 4-8%. Flare pass in the edit allowed | L7 product: sun behind the panel (backlit), coloured spill on a wall or face | In: match cut #042 (shape) or cut on action (hand lets go). Out: hard cut |
| **End card** | Real design still | Edit push 3-5% | none (real artwork) | In: hard cut or fade if the music resolves. Out: fade to black #187 last 0.3 s |

Count rule from the earlier doc still holds: 3-4 moving shots in a 9-shot ad. What changes: the moving shots now use stronger, different moves (arc, parallax push, pull-back reveal, crane), and the still shots change angle at every cut.

## 1.3 Lighting setups (named, reusable)

| ID | Use | Words that work (start-frame prompt) |
|---|---|---|
| L1 grief | stakes, absence | "single soft daylight from a window at camera-right, cool overcast tone, deep shadow side, no fill, faint dust in the beam" |
| L2 memory | flashback | "backlit by a bright window behind him, warm haze, soft glow around hair and shoulders, low contrast, slightly faded" |
| L3 golden window | hook, reunion | "low late-afternoon sun from a window at camera-left, long warm light across the floor and wall, soft shadows, warm amber" |
| L4 warm joy | gift, laugh, hug | "warm late-afternoon window light from camera-left as the key, soft bounce fill from the room, thin warm rim light on hair from behind, gentle 2:1 contrast" |
| L5 practical | evening, intimate | "a warm table lamp beside him as the only key, cool blue-hour window behind, warm face against blue background" |
| L6 tender close | tearful warmth | "soft window light at three-quarter from camera-left, small bright catchlights in the eyes, natural skin texture, subtle shadow under the cheekbone" |
| L7 product light | panel in window | "sunlight coming through the glass panel from behind, coloured light falling softly on the wall and his face" (the panel itself must be in the start frame, never named into existence) |

Skin and realism add-ons (image models, start frames): "natural skin texture with visible pores, fine lines around the eyes, soft subsurface glow where light passes the ear, small catchlights in both eyes". Avoid "flawless", "perfect skin", "airbrushed", "8k", "unreal engine". [E: vicsee, sozee, kenerateai]

Grief vs joy vs reunion in one line each [J, from E sources on ratio and key]: grief = one soft side source, high ratio, cool, empty space; joy = warm, low ratio, light *on* the faces, rim for sparkle; reunion = backlight that wraps two people into one shape, warm.

### Lighting prompt template

For a **start frame** (Nano Banana Pro, Seedream, GPT Image):
```
[Source: what and where, off-screen if it is a window/lamp] + [side: camera-left/right, behind, above]
+ [quality: soft/hard] + [colour/temperature] + [fill: none / soft bounce / ratio]
+ [rim or back light, if any] + [one atmosphere cue: haze, dust in the beam] + [skin cue: catchlights, pores]
```
Filled examples:
- Grief, empty dog bed: "Soft grey daylight from a window just off-screen at camera-right, falling across the empty bed; the left half of the room in deep shadow, no fill; faint dust floating in the beam; cool, quiet tone."
- Joy, grandpa with gift: "Warm low sun from a window off-screen at camera-left as the key on his face, soft bounce fill from the cream wall, a thin warm rim on his white hair from behind, gentle contrast; small bright catchlights in his eyes, natural skin with fine lines and pores."
- Evening memory: "A warm table lamp at frame-right is the only light on her face, a cool blue-hour window soft-focus behind her, warm skin against blue."

For a **video prompt** (i2v): one light sentence, only what changes or must stay.
- "The warm window light on his face brightens slightly as he lifts his head into it." (light change motivated by his move)
- "Sunlight slowly drifts across the wall behind her; the light on her face stays soft and steady." (light moves, face protected)
- "A soft lens flare blooms from the window at camera-left and fades." (prefer adding this in the edit)

## 1.4 Shot design: angles and lens

| Angle / framing | Use | Never / caution |
|---|---|---|
| Eye level | default for faces, honesty | |
| Low angle #177 (slight, 10-20°) | joy, pride, the giftee "grows" when he sees the gift | strong low angle on grief reads heroic, wrong |
| High angle #178 | loneliness, loss, the empty room | on the giver: makes them look small or guilty |
| Over-the-shoulder #180 | hand-offs, reactions seen from the family (keeps family connection in frame) | casting must still match caption (shoulder belongs to the right person) |
| POV #179 | the receiver reading the name | hands in POV inherit cuffs; check casting |
| Insert / detail #185, ECU #184 | paper, hands, the name (real design), dog tag | ECU of eyes only once per ad |
| Profile | quiet thought, two-shot of giver and receiver | |
| Dutch #036 | never in gift or grief ads | unsettling |
| Bird's-eye #181 | an optional opener (family on a sofa) | not for faces |

Lens feel [J, E: prompt-architects]: write "85mm portrait lens, shallow depth of field" for faces (background soft, the person sharp); "35mm" for rooms and two-shots so people sit in context. Foreground framing (a shoulder, a door frame, a plant, the gift box edge in soft focus) gives depth for free and makes any later push read as real movement through space.

Depth layers in every people frame [J]: soft foreground edge, sharp subject, softer background with a light source. Three layers are what make a push or arc show parallax; a flat wall behind a face makes every move look like a crop.

Vertical 9:16 notes [J]: faces in the upper third, keep the top 14% and lower 35% clear for captions (existing caption-safe rule); OTS works well vertically because the shoulder can fill one side edge; arcs read stronger than pans in 9:16 because horizontal travel is short.

## 1.5 Camera moves: what they say and how big

| Move (ID) | Says | Size and speed for a 2-5 s vertical shot | Where to make it |
|---|---|---|---|
| Dolly in / push-in #027 | this matters, joy or understanding arrives | 10-20% face growth over 3-4 s, eased; on a medium shot | H3 (tested, 15% in 3.2 s held the panel); edit on close and product shots |
| Push-through foreground (#027 past an edge) | we step into the moment, intimacy | the foreground edge slides out of frame by the end; 10-15% | Kling 3.0 or Seedance Mini (needs parallax); not a crop |
| Pull-back / dolly out (reverse #027) | release, reveal of the family, ending | 15-25% over 4-5 s | Seedance 2.0 Mini (H3 weak at this); or generate wide and edit-pull |
| Arc / orbit #030 | celebration, seeing someone in a new light | 15-25° around a person, slow; never 360 | Kling 3.0 (smoothest sustained moves); Mini rocks camera height, risky on faces |
| Truck / tracking #029 | following a journey, walking to the window | walking pace, constant | Mini or Kling |
| Crane up #031 / pedestal #169 | uplift, final release, looking up to the light | rise 1/4 frame height over 4 s | Mini |
| Tilt #026 | reveal from hands up to the face, or face up to the window | slow, ends on the subject | any; H3 fine |
| Pan #025 | survey a room; slow pan across a real design still | 10-15% of frame width | edit on stills; generated pans are weakest of all in 9:16 |
| Handheld #034 | memory, home video, raw moment | light shake only | prompt "gentle handheld" on H3/Kling, or add in the edit |
| Steadicam / follow #173/#174 | walking into the house, arriving | slow glide | Kling or Mini |
| Rack focus #033 | shift attention panel -> face | cut instead | models redraw both planes; use a cut |
| Slow motion #037 | one sacred moment (the hug, the dog memory) | 0.5x, once per ad | generate at normal speed with motion, slow in edit with frame blending, or ask "slow motion" on Kling (it already leans slow-mo) |
| Speed ramp #038 | energy into a reveal | in edit only | ffmpeg `setpts` segments |
| Dolly zoom #032 | shock, vertigo | never in our ads | |
| Whip pan #043 | energy, time jump | transition only, in edit, rare | edit |

### Camera-move prompt template (i2v)

```
[Camera move, named, with direction and speed] [start framing -> end framing],
[what the subject does during it: one action, body-part specific],
[what stays fixed: product upright, same size against his face, background steady],
[one light sentence if light changes]. [Model-specific camera tag if any: Hailuo [Push in]]
```
Lead with the camera move; models weight the first words most. [E: image-to-video-prompt-method.md §1]

Filled examples:
- Joy, arc (Kling): "Slow arc of the camera to the right around him, from a three-quarter view to almost facing him, as he laughs and looks up from the panel to his grandchildren; the panel stays upright in his hands, same size against his chest; background steady."
- Joy, OTS push-through (Kling/Mini): "Slow dolly-in past the granddaughter's soft-focus shoulder at frame-left toward grandpa, from medium shot to medium close-up, the shoulder slides out of frame as he bursts into laughter; the panel stays upright and the same size against his chest."
- Release, pull-back (Mini): "Slow pull back from the two of them at the window to a wide view of the whole family in the warm living room; the hung panel stays fixed on the glass; people keep their faces and proportions."
- Reveal, tilt (H3): "Slow tilt up from his hands holding the open box to his face as his eyes fill with tears. [Tilt up]"
- Hook, push-through (Kling): "Slow dolly forward through the gap in the half-open door toward the empty dog bed, the door edge sliding out of frame; dust floats in the window light."
- Locked joy (H3): "Locked-off camera, perfectly still. He laughs, head tipping back, then pulls the boy closer with his free arm. [Static shot]"

## 1.6 Transitions tied to camera

| Transition | How it is built | Use in our ads | Camera plan it needs |
|---|---|---|---|
| Hard cut | default | most joins | change angle or size at least 30% between shots, or it reads as a jump cut |
| Cut on action | cut mid-motion (paper sliding, panel lifting) | 2-4 per ad | both clips show the same action at compatible speed; 4-8 frames of motion each side |
| Eyeline match | A looks, B shows what A sees | POV -> reaction pairs | A: face turns or looks off-screen in the right direction; B: from roughly that direction |
| Shot / reverse | giver then receiver, opposing OTS | the hand-off | 180° rule: keep both on their sides |
| Match cut #042 | same shape and position (round box lid -> sun disc, dog in photo -> dog shape in coloured light) | 1 per ad at most | frame B composed to match A's shape, size and place; best from first/last-frame planning |
| Motion-matched cut | a move continues across the cut (push-in ends, next shot continues pushing; pan right into pan right) | links the hook to the second shot, or the peak | same direction and speed in both clips |
| Foreground / object wipe | a body, door edge or hand fills the lens, cut on the fully covered frame | time or place jump (outside -> inside) | A ends with something crossing close to the lens; B starts with it leaving |
| Light / flare transition | frame washes bright through a window flare or white, then opens on B | memory in or out, the light-through-panel moment | edit-only: `fade=color=white` or a screen-blended flare; A ends looking into a bright window |
| Focus-pull transition | A defocuses, B starts defocused and sharpens | memory, time passing | edit-only: animated `gblur`; cheaper and safer than generated rack focus |
| J-cut #047 / L-cut #048 | audio leads or trails the picture | into the peak (music swell, laugh), out of grief (room tone) | no camera requirement; our strongest, free tool with no VO |
| Cross dissolve #044 | overlap | one per ad, time or memory | both clips with 0.5 s handles |
| Fade to black #187 | | ending only | |
| Smash cut #046, whip pan #043, glitch, zoom punch, spin | | never in grief or gift ads | |

How emotional film ads sequence these [J, E where noted]: the Thai Life and Pantene films by Thanonchai observe with a mostly still or soft handheld camera, cut plainly, let the music carry, and hold on faces after the beat; the movement and the music lift arrive together at the turn [E: selfstorming, socialbeta]. Holiday hero films (John Lewis) are built so short vertical moments cut out cleanly, so each key moment is a self-contained shot with a clear action [E: adland discussion, adspyder]. The pattern: plain cuts in the setup, one or two motivated moves at the turn and the peak, sound bridges into the peak, a long hold at the end.

### Gimmick guard

Read as gimmicky in a grief or gift ad [J, E: clipmasters "social: universally hard cuts", own rules]:
- more than one "showy" transition (flare, wipe, match cut) per ad; choose one;
- any whip, spin, glitch, zoom punch, smash cut, dolly zoom, Dutch angle, barrel roll, FPV;
- a move on every shot, or the same push on every moving shot;
- a move with no reason in the story (the camera arcs while nothing changes);
- compound moves (push plus arc, pan plus tilt);
- slow motion more than once;
- light changing with no source (a face brightens while the room does not);
- a lens flare from a light that is not in the scene;
- generated rack focus (both planes redraw);
- a dissolve between ordinary scenes, or in the hook window.

## 1.7 Model routing per move (kie.ai first)

Current house routing stays: H3 default for people, Seedance 2.0 Mini for big moves, edit for close product and name shots (`video-team/adapters/README.md`). This table adds moves the routing table has no row for. Rows marked "test" have outside evidence only: run one shot before using in a batch (test-one-shot rule), then add the row to the adapters table.

| Move / job | First choice | Why | Fallback | Status |
|---|---|---|---|---|
| Locked camera, people acting | H3 `[Static shot]` | own tests, best people motion per $ | Omni Flash (PlenxAI) | own evidence |
| Slow push-in on a medium shot, held product | H3 | own K09 S6 test: 15% in 3.2 s, panel size held within 7% | edit push | own evidence n=1 |
| Push-in on close product or name | edit crop | generators over-zoom and redraw (own B6b) | | own evidence |
| Arc 15-25° around people | **Kling 3.0** i2v | smoothest sustained moves, fewest frame hiccups; Seedance rocks camera height ±25° | Seedance 2.0 Mini | test |
| Push-through foreground, parallax | Kling 3.0 | same; good at slow cinematic moves | Mini | test |
| Pull-back reveal, dolly out, crane, tracking | Seedance 2.0 Mini | own tests: H3 weak at these; Mini orbit reached 20-30° | Kling 3.0 | own evidence (Mini) |
| Light change inside a shot (sun drifts, light blooms) | Kling 3.0 or Veo 3.1 | Kling parses light direction; Veo strongest on light and atmosphere | H3 | test |
| First+last-frame in-shot move between two approved frames | Kling 3.0 or Veo 3.1 (both support it); H3 and Seedance also listed | lets us pin both ends (product exact at both) | | test |
| Lens flare, light leak, white wash, defocus transition, whip blur, speed ramp, slow motion, dissolve | **ffmpeg** | cheap, exact, repeatable | | house rule |
| Veo 3.1 generally | for one hero shot only | cost; best light realism and native audio we do not use | | J |

Route lock: one ad uses one video route where possible (grade and skin tone match). If a single shot goes to Kling, check the grade at both its cuts and match it in the edit.

### ffmpeg recipes for edit moves and transitions (sketches)

- Smooth push: upscale first (`scale=iw*4:ih*4:flags=lanczos`), animate `crop` with an eased expression, scale back to 1080x1920. `zoompan` steps on slow moves. [E: roughworks]
- Dissolve: `xfade=transition=fade:duration=0.5:offset=<t>`.
- White wash (memory, light transition): `xfade=transition=fadewhite:duration=0.6`.
- Wipe: `xfade=transition=wipeleft` (only for an object wipe that matches a real occluder).
- Defocus transition: `gblur=sigma='<ramp>'` on the tail of A and head of B, then a short `xfade`.
- Flare: a pre-rendered flare plate blended with `blend=all_mode=screen`, opacity ramped over 0.4-0.6 s, placed at the window side of the frame.
- Speed ramp / slow motion: split with `trim`, `setpts=2.0*PTS` for 0.5x, `minterpolate=fps=60:mi_mode=mci` for blending; check faces for warping.
- Whip blur: `tblend` plus horizontal `boxblur` on 4-6 frames each side of the cut; for energy cuts only, never in grief beats.

---

# PART 2. EVIDENCE

## 2.1 Lighting for realism and emotion

- [E] Direction drives mood and depth: "Front lighting makes features appear flat and diminishes drama. Side lighting creates depth and dimension. Backlighting creates silhouettes or rimming effects." "Window light coming in from the left reveals a lot more information than natural light." Kling "parses direction cleanly" ("side-lit from camera left", "backlit halo"). "Start at a 2:1 key-to-fill ratio." Lock direction "from camera left/right" to avoid drift. Use 2-3 lighting traits, gentle words. https://kling.ai/blog/professional-ai-video-lighting-techniques-tips
- [E] Generic vs specific table: "cinematic lighting" -> "warm Kodak grade, window key at 45 degrees, copper bounce"; "natural lighting" -> "soft window light from camera-left". Sourceless "natural/bright lighting" is "the number one cause of flat AI video". Two sources max, three at most; pick one temperature. Soft diffuse = calm; hard directional = tension; warm rim = romance. https://videoai.me/blog/kling-ai-lighting-prompts
- [E/J] Always specify source plus direction together: "soft north-window key from the left, low fill" is directable, "soft light" is not. Veo 3.1, Kling 3.0 and Sora 2 parse "35mm lens", "low-angle dolly in", "golden-hour side light". Environmental motion (hair, fabric, dust) sells realism. https://prompt-architects.com/blog/27-direct-ai-video-like-filmmaker
- [E/J] Lighting term tables per model: golden hour works across models; blue hour best on Seedance and Hailuo; "practical light sources only, lamps and windows motivated by scene" for Hailuo; three-point "key from left, fill from right, rim from behind" works on all five tested. https://aivideobootcamp.com/blog/cinematic-ai-video-prompts-2026
- [E] Three-point architecture: key sculpts, fill sets shadow density, rim separates; contrast ratio 2:1 even, 4:1 moderate drama, 8:1 high-contrast. Soft for warmth and intimacy, hard for drama. https://www.skillsdirectory.com/skills/jeffreytse-design-scene-lighting-plan ; https://fiveable.me/advanced-cinematography/unit-2/lighting-ratios-contrast/study-guide/uZY2xJd1LWWBlOeu
- [E] Motivated lighting: light appears to come from something in the scene, so the audience "believes the world rather than noticing the rig". High-key = open, safe, upbeat; low-key = dramatic, tense. https://www.aiprocinematography.com/cinematic-lighting-fundamentals
- [E] Low-key (high ratio) is used for "suspense, secrecy, danger, grief"; high-key feels "happy and safe". https://tijusacademy.com/blogs/media-school/how-lighting-color-affect-mood
- [E] The fill sets the ratio and the mood; the key establishes the motivated source's direction. https://www.youtube.com/watch?v=n1EKLvdUSac
- [E] Plastic AI skin is missing subsurface scattering; fix it by specifying light source, direction, diffusion and temperature rather than quality keywords. https://vicsee.com/blog/ai-portrait-plastic-fix
- [E/J] Skin cues: pores, vellus hair, subsurface scattering, and they "need angled lighting to appear"; catchlights read as "life" in eyes; avoid "airbrushed", "flawless", "unreal engine". https://sozee.ai/resources/realistic-skin-texture-ai-portraits ; https://www.creatifyai.in/blog/mastering-photorealistic-skin-texture-lighting-prompts ; https://kenerateai.com/prompts/hyperrealistic-portrait
- [E] Lighting IDs available for naming: Backlighting #097, Rim light #098, Silhouette #099, Split #100, Rembrandt #101, Butterfly #102, Golden hour #103, Blue hour #104, Bokeh #105, Lens flare #109, Vignette #112, Low-key #114, Film grain #118, Light leak #119. `motion-prompt.mjs list --pack photo`
- [E, own] Naming a light source can make the model build it in frame (stained-glass window, redrawn product). Named sources stay off-screen. `05-visual-director.md` c12.
- [J] For i2v, light words that contradict the start frame cause relighting flicker or a redraw. So light is set in the frame, and the video prompt names only light that moves.

## 2.2 Shot design

- [E] "On an actor's face? A static shot is your best bet"; push-in for intimacy or a decision; pull-out for isolation or finality; tilt-up or boom for awe. https://grasp.study/modules/40faebbc-9793-4a0b-b1bf-c9a121ab2c89/lessons/1e4cf865-3d6f-4813-9299-429aa80d92b6
- [E] Angle and framing IDs: Low angle #177 ("the person looks big"), High angle #178 ("the person looks small"), POV #179, OTS #180 ("foreground soft, subject sharp"), Establishing #183, ECU #184, Insert #185, Dutch #036. `motion-prompt.mjs list --pack camera2`
- [E] Seedance and other models default to a static shot if no move is named. https://clipia.ai/en/blog/seedance-2-vs-kling-3-vs-veo-3
- [J] Depth layers and foreground framing: standard cinematography practice; for AI it matters more because parallax is the only thing that separates a real camera move from a crop.

## 2.3 Camera movement and emotional effect

- [E] "A push-in tells them something is about to matter. A static frame tells them to sit with what they already know ... resist the temptation to stack moves." https://www.shortfilmcentral.com/what-does-camera-movement-convey-in-film
- [E] Commercial pattern: open with a slow push-in, static for key messages, handheld for raw personal moments, locked-off for the close. https://www.spielcreative.com/blog/static-vs-dynamic-camera-movements
- [E] Small scale change over long time = documentary feel; big change over short time = social punch-in. https://www.styleframe.ai/blog/ken-burns-effect-inshot
- [E, own] K09 S6 on H3: slow push-in on a medium held-product shot, 15% face growth by 3.2 s, smooth, identity held, panel size within 7%. `marketing/facebook-ads/MJ4U-003-C0/K09/camera-plan.md`
- [E, own] A "very slow push-in" on a hung panel became about 2x zoom and the artwork was redrawn (B6b). `PLENX-BATCH-STATUS.md` line 52.
- [J] Owner feedback that a slight zoom "makes no impact" fits the source above: a crop zoom has no parallax, so it reads as a punch-in on a flat picture. Moves that change the viewpoint (arc, push past a foreground, pull-back reveal, crane) read as a camera in the room.

## 2.4 Transitions

- [E] Hard cut is the default; dissolve = time or memory; fade = ending; "Social short-form: universally hard cuts." https://clipmasters.io/video-editing-terms/hard-cut
- [E] J-cut for anticipation, L-cut for reaction and emotional beats; cutting on action hides the cut; match cut links two ideas. https://loopdesk.ai/blog/j-cut-and-l-cut-explained ; https://loopdesk.ai/blog/types-of-cuts-in-video-editing
- [E] Dissolves 24-48 frames are gentle and dreamy, 6-12 frames a "soft cut"; washes to white suggest memory. https://creativehut.org/library/cuts-and-transitions
- [E] Hold 6-12 frames after the key action; emotion arrives after the expected cut. https://cursa.app/en/page/pacing-and-structure-making-cuts-feel-invisible-and-intentional ; https://www.unicademy.site/post/the-art-of-the-cut-editing-techniques-for-pacing-and-storytelling
- [E] Transition table for AI clips: occlusion (cut on the fully covered frame), whip pan (blurriest frames, two clips same direction), match cut (matching shape and position). "Occlusion and whip pans still tend to be easier to control as two clips." https://iosur.com/en/posts/ai-video-transition-prompts
- [E] Where to cut generated transition clips: push-through just after the threshold; whip pan at peak blur; flash at maximum overexposure; object wipe when the object fully covers the frame. Kling makes clean whip pans. https://www.veo3ai.io/blog/veo3-scene-transition-guide
- [E] First+last frame: start and end frames must pass an overlay test (same crop, horizon, perspective, lighting direction and softness); define one transition motion; forbid cuts; "match cut" is the easiest high-success transition. https://veo3gen.app/blog/veo-31-firstlast-frame-2026-a-creators-guide-to-seamless-transitions-outfit-chan ; https://www.veo3gen.app/blog/first-and-last-frame-in-veo-31-as-of-2026-02-24-a-creator-faq-for-smooth-transit
- [E] First+last frame is supported on Kling (2.5 Turbo, 3.0, O3), Seedance (1.5 Pro, 2.0, 2.5), Veo 3.1, Wan 3.0, MiniMax H3 and others. Add a short motion description anyway. https://kolbo.ai/blog/first-last-frame-ai-video
- [E] Thai Life "Unsung Hero": "naturalistic and observational camerawork, combined with thoughtful framing", music carries the lift. https://www.selfstorming.com/tools/libraries/campaigns/thai-life-insurance-unsung-hero ; Pantene "You Can Shine" film language serves the plot. https://socialbeta.com/t/101470
- [E/J] John Lewis 2026 discussion: the hero film's key moments are shot to "cut vertically for a reel"; criticism that it "moved too quickly" and lost the emotional pull. https://www.youtube.com/watch?v=Z3FfHQlw_Sc ; https://studioeast.digital/insights/the-john-lewis-christmas-ad-2026-and-the-power-of-emotion-in-marketing ; structure for cut-downs: https://adspyder.io/blog/john-lewis-christmas-advert
- [J] Gap: no source measured transition counts in these ads. Cheapest way to turn this into [E]: run `rea-video` on two Thai ads and one holiday ad, count transitions by type and moving shots.

## 2.5 What current models execute

- [E] Kling 3.0 Pro: "On sustained camera moves (a dolly, a crane arc, a handheld track), Kling produces fewer frame-to-frame hiccups." https://seedance2-api.com/blog/seedance-2-0-vs-kling-3-0-vs-veo-3-1
- [E] Seedance 2.0 exposes orbit, dolly, crane, static and lighting direction / shadow density as controls on some APIs. https://tryinfer.com/compare/kling-3-0-pro-vs-seedance-2-0-pro
- [E] 8 s product orbit test: Seedance 2.0 Mini's orbit reads most clearly (motion peak 4.6), Kling 3.0 Turbo closest to locked (1.5), Veo 3.1 Fast orbit "most timid". https://vidlux.ai/blog/veo-vs-kling-vs-seedance
- [E] Kling 3.0 "for physics, fluids, slow cinematic moves"; Seedance edges out on human identity hold, Kling on objects. https://forvideo.ai/compare/seedance-2-0-vs-kling-3-0
- [E/J] Pick Kling when the prompt starts with a person's expressive action; Veo when it starts with camera, location or light; Seedance for "first this, then that". https://createglow.com/blog/seedance-vs-kling-vs-veo
- [E] A YouTube lighting test found Kling 3.0 followed lighting instructions better than Seedance 2.0 in some shots. https://www.youtube.com/watch?v=nXMOVtuIkO0
- [E] Turntable test: Seedance 2.0 rocked camera height about ±25°, Kling 3.0 about ±4°; asked for a camera-only move over people, both animated the people anyway. https://roughworks.ca/blog/kling-vs-seedance
- [E] Hailuo/MiniMax: bracket camera commands, 1-2 per bracket; `[Static shot]` reduces drift; strength is body motion, not camera travel. https://minimax-ai.chat/models/minimax-hailuo-director-models
- [E, own] H3: pull-backs, dolly-outs and orbits weak; Mini follows big moves; Mini orbit 20-30° in 2-3 s. `video-team/adapters/README.md`.
- [J] Omni Flash (PlenxAI): no outside camera test found; treat like H3 until tested.
- [J] Seedance 2.5 is referenced by vendors (up to 30 references, 30 s); our own Test E found 2.0 better on people. No camera-move evidence specific to 2.5 found here.
