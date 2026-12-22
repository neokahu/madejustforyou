#!/usr/bin/env python3
"""Write the v3 frame job files (PlenxAI nano-banana-pro 2K) for PFN-COUPLE-C0. Writes JSON only; runs nothing.

Pass 1 (scene, "-s1"): every shot. People come from the CP-2 v2 frame + cast portraits. Product shots leave the
  product's place empty (palm open / lap or table clear) so pass 2 can place it in a red box drawn at true size.
Pass 2 (red-box, "-s2"): written later by redbox.py once pass 1 is measured (Image 1 = scene with red box,
  Image 2 = product). Pass 3 ("-s3"): one blend pass over the placed frame (Image 1 = placed frame, product:true).
The locked size / staging / light lines are pasted from shotlist.json word for word; people shots carry SKIN.
"""
import json, os

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = "products/photofigure-figurine/ads/PFN-COUPLE-C0/refs/"
SKIN = ("natural skin texture with visible pores, fine lines around the eyes, small catchlights in both eyes, "
        "real everyday people, not models")
WARD = ("She wears her dusty-pink cardigan over a white top and he wears his charcoal knit sweater; "
        "both ring fingers bare, five fingers on each hand.")

SUF = os.environ.get("SUF", "")
# r1 (2026-12-22): "Top sixth: plain wall" was drawn as a flat letterbox band on 10 of 11 scenes
TOP = "No faces in the top sixth; the room continues there, no flat band." if SUF else "Top sixth: plain wall, no faces."
EXTRA = {} if not SUF else {
 "CPA-1a": ["She keeps the auburn hair and freckles of Image 1; he keeps his dark hair and short beard."],
 "CP-3b": ["Her lap holds NO box and NO figurine yet."],
 "CP-4": ["The frame's picture side faces him and us, not its back."],
}
sl = json.load(open(os.path.join(B, "shotlist.json")))
S = {s["id"]: s for s in sl["shots"] + sl["arm_b"]["shots"]}

# per shot: (refs for pass 1, scene text, empty-place text for product shots)
P1 = {
 "CP-2": ([R+"FF-CP-2-v2-1280.jpg", R+"CAST-HER-34-1280.jpg", R+"CAST-HIM-front-1280.jpg"],
   "Medium two-shot in profile at coffee-table height, grey sofa, Valentine's evening: he at frame-left, she at frame-right. "
   "The box is a plain deep-red box about 20 cm long with a deep-red satin ribbon. He has a nervous, hopeful smile; she is "
   "curious. A small wooden photo frame stands soft on the coffee table at bottom-left.", None),
 "CPA-1b": ([R+"FF-CP-2-v2-1280.jpg", R+"CAST-HIM-front-1280.jpg", R+"CAST-HER-34-1280.jpg"],
   "Medium close-up on him over her right shoulder, her auburn hair and pink shoulder soft at the right edge, low in frame. "
   "He sits turned toward her, looking into her eyes, a nervous smile opening into a wide relieved smile; his hands below "
   "the frame. Nothing in his hands.", None),
 "CPB-1a": ([R+"FF-CP-2-v2-1280.jpg", R+"CAST-HIM-front-1280.jpg"],
   "Her point of view from the sofa, eye height, slightly low: he leans in, face in the middle third, eyebrows lifted, a "
   "nervous hopeful half-smile, and passes her the closed plain deep-red box (about 20 cm long, a little longer than his hand) "
   "held level by its sides, ribbon tied; her two hands in dusty-pink cuffs rise from the bottom edge to take it.", None),
 "CPB-1b": ([R+"FF-CP-2-v2-1280.jpg", R+"CAST-HIM-front-1280.jpg"],
   "High angle over her right shoulder, her hair and pink shoulder soft at the right edge: the closed plain deep-red box rests "
   "level between them at her chest height; her two hands hold its near end, his two hands slide off its far sides, his "
   "right thumb on the edge; his face soft beyond, eyes on her face. Exactly four hands.", None),
 "CP-3a": ([R+"FF-CP-2-v2-1280.jpg", R+"CAST-HER-front-1280.jpg"],
   "Medium close-up on her from a low angle at coffee-table height past a soft candle in the bottom-left foreground; face in "
   "the middle third; the closed plain deep-red box flat on her knees at the bottom of frame; her right fingers pull one ribbon "
   "end and the bow slides loose; she glances up toward him off-screen at frame-left with a small curious smile.", None),
 "CPA-1a": ([R+"FF-CP-2-v2-1280.jpg", R+"CAST-HER-front-1280.jpg", R+"CAST-HIM-front-1280.jpg"],
   "Close two-shot, eye level: she fills the right two-thirds, eyes wet, left fingertips at her lips; he is at the left "
   "edge in soft profile.",
   "Her right palm is open and EMPTY at chest height; the figurine comes in the next pass."),
 "CP-5": ([R+"FF-CP-2-v2-1280.jpg", R+"CAST-HER-front-1280.jpg", R+"CAST-HIM-front-1280.jpg"],
   "Medium close-up on her over his left shoulder (his hair and shoulder soft at the left edge); her eyes wet and shining.",
   "In this pass her right palm is open and EMPTY in the lower third near her chest: the figurine is added in the next pass."),
 "CP-6": ([R+"FF-CP-2-v2-1280.jpg", R+"CAST-HER-34-1280.jpg", R+"CAST-HIM-front-1280.jpg"],
   "Medium two-shot, eye level; her hair soft in the right foreground, his face beyond, smiling, eyes closed.",
   "In this pass her right hand rests open and EMPTY, palm up, on his chest: the figurine is added in the next pass."),
 "CP-4": ([R+"FF-CP-2-v2-1280.jpg", R+"CAST-HER-front-1280.jpg"],
   "Close-up at his eye height: a small wooden photo frame (about 13 by 18 cm, blank light print) in her left hand; her face "
   "soft behind, lips parting. Shallow depth of field.",
   "Her right palm is open and EMPTY; the figurine comes in the next pass."),
 "CP-3b": ([R+"FF-CP-2-v2-1280.jpg", R+"CAST-HER-34-1280.jpg"],
   "High angle over her right shoulder down into her lap, her hair soft at the right edge; a loose deep-red ribbon on her lap.",
   "The box with the figurine comes in the next pass, between her hands."),
 "CP-7": ([R+"FF-CP-2-v2-1280.jpg"],
   "Later that evening, a high three-quarter view down onto the wooden coffee table: two lit candles in small clear tea-light "
   "glasses (each about 6 cm wide) low at frame-left, a loose deep-red ribbon, the sofa and lamp soft in the background. "
   "Lower third of the frame is plain table.",
   "In this pass the middle of the table is EMPTY: the open box with the figurine is added in the next pass."),
}

for sid, (refs, scene, empty) in P1.items():
    if SUF and sid not in os.environ.get("ONLY", sid).split(","):
        continue
    s = S[sid]
    roles = ("Using Image 1 as the room and both people (faces, hair, clothes) and the other images as the cast's "
             "exact faces, create a real vertical photo.") if s.get("people") else \
            "Using Image 1 as the room and evening light reference, create a real vertical photo."
    parts = [roles, scene, "Staging: " + s["staging"] + "."]
    if s.get("size"):
        parts.append("Size: " + s["size"] + ".")
    if empty:
        parts.append(empty)
    parts.append("Light: " + s["light"] + ".")
    if s.get("people"):
        parts += [WARD, SKIN + "."]
    parts.append(TOP)
    parts += EXTRA.get(sid, [])
    parts.append("No text.")
    job = {"kind": "image", "model": "nano-banana-pro", "server": "business", "resolution": "2k", "aspect_ratio": "9:16",
           "shot": sid, "pass": "scene", "prompt": " ".join(parts), "reference_images": ["@file:" + r for r in refs]}
    out = os.path.join(B, "_build", f"FF-{sid}-v3-s1{SUF}.json")
    json.dump(job, open(out, "w"), indent=1, ensure_ascii=False)
    print(f"{os.path.basename(out)}: {len(job['prompt'].split())} words, {len(refs)} refs")
