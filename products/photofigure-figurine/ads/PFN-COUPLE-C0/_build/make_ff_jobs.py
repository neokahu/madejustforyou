#!/usr/bin/env python3
"""Write the first-frame job files (one per shot in shotlist.md) for BOTSD. Run from PFN-COUPLE-C0/.
Prompts kept under the guard's 250-word cap; FIG lock and size anchors are the shotlist.md locks (shortened only where the
reference image already carries the detail). CPA-1b was submitted from the first, longer version (181 words)."""
import json
C = {"HIMf": "cast/CAST-HIM-front.png", "HIM34": "cast/CAST-HIM-34.png", "HERf": "cast/CAST-HER-front.png",
     "HER34": "cast/CAST-HER-34.png", "FIG": "inputs/couple-figure-front.png", "PHOTO": "inputs/couple-photo-pier.png",
     "BOX": "../PFN-FS-C0/box-options/BOX-C2-garden.png"}
ROLE = {"HIMf": "HIM (character)", "HIM34": "HIM (character)", "HERf": "HER (character)", "HER34": "HER (character)",
        "FIG": "the couple figure (product, copy exactly)", "PHOTO": "the pier photo (the print)",
        "BOX": "the gift box design (ignore the figurine inside it)"}
FIG = ("the couple figure: a small hand-painted resin statue, matte painted finish, about 12 cm tall, both standing on one plain "
       "white round base, his arm around her shoulders, her right hand on his chest, whole and front-on, a painted statue, never real people")
HELD = "upright on her open right palm at chest height, a little shorter than her hand and about half her head height, never flat like a tray"
BOX = ("the deep-red window box, about 20 cm tall, as tall as her head from chin to crown, blank ivory band with a thin gold border on top, "
       "front flap hinged on the left and lined in charcoal velvet, painted-garden back wall")
CLOSED = "flap shut, a deep-red satin ribbon round it low down, bow at the lower front corner"
ROOM = "Valentine's evening, a lamp-lit living room, grey sofa."
L5 = "Light: warm lamp key from camera-right, cool blue-hour window behind."
L6 = "Light: soft three-quarter key, catchlights, natural skin texture."
L4 = "Light: warm key, soft fill, thin warm rim on their hair from behind."
CON = "Photographic, shallow depth of field. No text or logos. No rings. Five fingers per hand."
TOP = "Upper fifth of the frame: plain wall, no faces."
S = {
 "CPA-1a": ("seedream-5.5", ["HERf", "HIM34", "FIG", "BOX"],
   f"{ROOM} Close-up two-shot, eye level, from the front-left. She sits screen-right, filling the right two-thirds. "
   f"She has just lifted {FIG}, {HELD}. On her lap at the bottom edge: the open box, {BOX}, flap swung left, ribbon loose, nest empty. "
   f"Her left fingertips at her chin; eyes wet and shining, deeply moved. He sits at the left edge, whole head in frame, soft profile turned to her, a nervous hopeful smile. {L6} {TOP} {CON}"),
 "CPB-1a": ("seedream-5.5", ["HIMf", "HERf", "BOX"],
   f"{ROOM} Her point of view from the sofa, medium shot, slightly low. He sits leaning toward her, a nervous hopeful half-smile, eyebrows lifted. "
   f"He holds the closed gift box upright by its sides in both hands at his chest, front square to the lens: {BOX}, {CLOSED}. The box is about as tall as his head. "
   f"Her two hands, dusty-pink cuffs, rise from the bottom edge toward it. {L5} {TOP} {CON}"),
 "CPB-1b": ("seedream-5.5", ["HIMf", "HER34", "BOX"],
   f"{ROOM} Medium close-up, high over her right shoulder, looking down at the hand-over: the closed gift box between them at her chest, {BOX}, {CLOSED}. "
   f"Her two hands (dusty-pink cuffs) hold its lower sides; his two hands hold its upper sides, his right thumb on the edge. Exactly four hands. "
   f"His face soft beyond, nervous hope, eyes on her. {L5} {CON}"),
 "CP-2": ("seedream-5.5", ["HIM34", "HER34", "BOX", "PHOTO"],
   f"{ROOM} Medium two-shot in profile from coffee-table height: he sits screen-left facing right, she sits screen-right facing left, her head at his chin height. "
   f"The closed gift box stands on her lap, side to camera: {BOX}, {CLOSED}. His right hand on his knee, a nervous hopeful smile, eyes on her. "
   f"She looks from the box to him, a curious half-smile. Bottom-left foreground: the pier photo in a small wooden frame on the coffee table, out of focus. {L5} {TOP} {CON}"),
 "CP-3a": ("seedream-5.5", ["HERf", "BOX"],
   f"{ROOM} Medium close-up on her from a low angle at the coffee table, a lit candle soft in the bottom-left foreground. "
   f"The gift box on her knees at the bottom of frame, its plain deep-red back to camera, a deep-red satin ribbon with the bow on top. "
   f"Her right fingers pinch one ribbon end. She glances up toward screen-left with a small curious smile. {L5} {TOP} {CON}"),
 "CP-3b": ("gpt-image-2.5-flare", ["BOX", "FIG", "HER34"],
   f"{ROOM} Close-up looking down over her right shoulder into the gift box upright on her knees, the box about 45 percent of the frame width: {BOX}. "
   f"Flap swung open to the left, velvet lining showing, loose ribbon on her knees. Inside on the velvet floor in front of the painted garden stands {FIG}, "
   f"a little over half the box's height. Ivory band blank. Her auburn hair soft at the right edge; her right hand at the open flap edge. {L5} {TOP} {CON}"),
 "CP-4": ("gpt-image-2.5-flare", ["FIG", "PHOTO", "HERf"],
   f"{ROOM} Close-up, square-on, eye level. On her open right palm stands {FIG}. Her left hand holds beside it a small wooden frame, about 18 cm tall, with the pier photo. "
   f"The figure is about two-thirds the frame's height; both front-on, mid-frame. Her face soft and out of focus behind them, lips parted, eyes on the photo, recognition dawning. {L6} {TOP} {CON}"),
 "CP-5": ("seedream-5.5", ["HERf", "HIM34", "FIG"],
   f"{ROOM} Medium close-up on her over his left shoulder, eye level; his ear and charcoal shoulder soft at the left edge. "
   f"Her eyes wet and brimming, a trembling smile, left fingertips at her lips, looking at him. In her right hand at chest height: {FIG}, {HELD}. {L6} {TOP} {CON}"),
 "CP-6": ("seedream-5.5", ["HIMf", "HERf", "FIG", "PHOTO"],
   f"{ROOM} Medium-wide two-shot, front three-quarter from the lamp side, eye level, both from the knees up with space around them. "
   f"She leans into him on the sofa, cheek on his chest, eyes closed, smiling, eyes wet; his left arm wraps her shoulders, cheek on her hair, a wide relieved smile. "
   f"Her right hand rests flat on his chest holding {FIG} upright by its base, facing camera, a little shorter than her hand. Their pose echoes the pier photo. {L4} {TOP} {CON}"),
 "CP-7": ("gpt-image-2.5-flare", ["BOX", "FIG", "PHOTO"],
   f"End card still life, later that evening, a dark wooden coffee table, table height, front-on. In the upper two-thirds: {BOX}, open, flap swung left, "
   f"{FIG} standing in its garden nest, a little over half the box's height. Ivory band blank and flat. Leaning at the box's right: the pier photo in a small wooden frame. "
   f"Two lit candles low at the left. Behind, the warm dark room melts into golden bokeh from a lamp and string lights. Warm candle glow, soft shadows. "
   f"Lower third: plain table front, clear. Photographic, shallow depth of field. No text or logos."),
}
for k, (model, refs, prompt) in S.items():
    roles = "References: " + "; ".join(f"Image {i} = {ROLE[r]}" for i, r in enumerate(refs, 1)) + "."
    j = {"kind": "image", "model": model, "ratio": "9:16", "resolution": "2k", "prompt": roles + " " + prompt,
         "images": ["@file:" + C[r] for r in refs]}
    if model.startswith("gpt"):
        j["quality"] = "high"
    json.dump(j, open(f"_build/FF-{k}.json", "w"), indent=1)
    print(k, len(j["prompt"].split()))
