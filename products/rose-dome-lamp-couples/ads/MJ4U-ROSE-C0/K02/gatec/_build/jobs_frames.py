#!/usr/local/bin/python3
"""K02 stage-1 first frames (PlenxAI nano-banana-pro 2K). One job JSON per frame next to this file.
Lock lines are PRODUCT-LOCK §2 / §9.8 word for word ({ROSE} = "an amethyst purple")."""
import json, os, sys

K = "products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0"
RF = f"{K}/K02/refs"
B = f"{K}/K02/gatec/_build"
CORE = ("The rose dome lamp from the reference: a small clear dome on a round black base, an amethyst purple rose "
        "inside, 21 cm tall, just under head height, its base narrower than a face.")
HELD = ("Held upright and level, its base resting on two cupped palms at the chest, its top below the chin, a little "
        "shorter than the forearm.")
HELD_OUT = "Held upright and level in both hands around its base, at arm's length in front of the chest."
IN_BOX = "Standing upright in the open plain white gift box, its upper half above the rim."
STAND = "Standing upright on the nightstand, the same size as in the size reference."
UNLIT = "Its lights are off; the rose shows in the room light."
LIT = ("Its tiny LED lights glow warm inside the dome; the glow stays a small soft pool on nearby skin and surfaces.")
PRINT = "The printed couple stays small on the front; no lettering appears on the dome."
TAIL = "Natural skin texture, true-to-life colour. Ten fingers each, ring fingers bare."

BEN_KIT = "he keeps the face and hair of Image 2, clean-shaven, in an oatmeal knit sweater"
BEN_LIV = "he keeps the face, hair and dark-green shirt of Image 2, clean-shaven"
BEN_BED = "he keeps the face and hair of Image 2, clean-shaven, in a grey t-shirt"
CLARA_UP = "she keeps the face, red curls, cream sweater and purple scarf of Image 3, her round glasses pushed up in her curls"
CLARA_ON = "she keeps the face, red curls, cream sweater and purple scarf of Image 3, her round glasses on her nose"
CLARA_BED = "she keeps the face and red curls of Image 3, her round glasses on her nose, in a lilac sleep t-shirt"

PU = f"{RF}/_build/P-CLEAN-K02-UNLIT-tight.png"
PL = f"{RF}/_build/P-CLEAN-K02-LIT-tight.png"
SMALL = "The lamp is small: its height is about two thirds of {who} head height."

def head(n_char=2, scale=False):
    s = ("Using Image 1 as the background, Images 2 and 3 as the man's and the woman's character references and Image 4 "
         "as the lamp's structure reference")
    if scale:
        s += ", and Image 5 as the lamp's size reference"
    return s + ", create a photograph."

JOBS = {
 "FF-HA": (head() + " Medium shot at a kitchen counter on a bright morning, eye level, 35mm, vertical frame, clear space "
   f"above both heads. {BEN_KIT}; {CLARA_UP}. He stands behind the counter in the centre-left, leaning on his left forearm "
   "on the counter, a pen in his right hand touching a blank yellow sticky-note pad lying flat on the counter. Right beside "
   "his right hand on the counter, at the same depth as his face, stands an open plain white gift box with "
   "the lamp in it, printed front toward camera. Far behind him at the big window on the right "
   "she stands looking out, softly out of focus, her whole body in frame. " + SMALL.format(who="his") + " " + CORE + " " +
   IN_BOX + " " + UNLIT + " " + PRINT + " Bright daylight from the window at frame-right. " + TAIL,
   [f"{RF}/LOC-KIT.png", f"{RF}/C1-Ben-V1.png", f"{RF}/C2-Clara-V2.png", PU]),
 "FF-HB": (head() + " Medium two-shot on a sage-green sofa in the early evening, camera low at chest height between them, "
   f"35mm, vertical frame, headroom above both heads. {BEN_LIV}; {CLARA_UP}. He sits at frame-left in three-quarter "
   "profile, his whole head and shoulders in frame, holding an open plain white gift box out toward her with both hands on "
   "the box's sides. She sits at frame-right facing him and the camera, leaning forward, both hands resting in her lap, "
   "smiling, curious. The box with the lamp is in the centre of the frame between them, at the same depth as "
   "their faces, the lamp's printed front toward camera. " + SMALL.format(who="her") + " " + CORE + " " + IN_BOX + " " +
   UNLIT + " " + PRINT + " Warm golden light from off-screen camera-right, deep blue dusk in the window behind. " + TAIL,
   [f"{RF}/LOC-LIV.png", f"{RF}/C1-Ben-V2.png", f"{RF}/C2-Clara-V1.png", PU]),
 "FF-2a": (head() + " Over-the-shoulder shot from behind the man at the kitchen counter on a bright morning, eye level, "
   f"35mm, vertical frame. {BEN_KIT}; {CLARA_UP}. The back of his head and his right shoulder fill the left edge of the "
   "frame, his whole head in frame. On the counter in the lower left lies a blank yellow sticky note, large and flat, his "
   "right hand holding a pen just above it. She stands by the big window in the middle right of the frame, her whole head "
   "and shoulders in frame, looking out of the window, sunlight rimming her curls. An open plain white gift box with the "
   "lamp in it stands on the counter at the right edge, printed front toward camera. " + CORE + " " + IN_BOX + " " + UNLIT +
   " Bright daylight from the window behind her. " + TAIL,
   [f"{RF}/LOC-KIT.png", f"{RF}/C1-Ben-V3.png", f"{RF}/C2-Clara-V3.png", PU]),
 "FF-2b": ("Using Image 1 as the background, Image 2 as the man's character reference and Image 3 as the lamp's structure "
   "reference, create a photograph. Medium close-up of the man at the kitchen counter on a bright morning, three-quarter "
   f"view, eye level, 50mm, vertical frame, clear space above his head. He keeps the face and sandy-blond side-parted hair "
   "of Image 2, clean-shaven, now in an oatmeal knit crewneck with the sleeves pushed up. On the counter in the lower right, "
   "right in front of him at the same depth as his face, stands an open plain white gift box with the lamp "
   "in it, printed front toward camera, the corner of a blank yellow note tucked beside the lamp inside the box. His right "
   "hand holds a striped dish towel by one corner just above the box,, a playful half-grin. "
   + SMALL.format(who="his") + " " + CORE + " " + IN_BOX + " " + UNLIT + " " + PRINT +
   " Daylight from a window at frame-right. " + TAIL,
   [f"{RF}/LOC-KIT.png", f"{RF}/C1-Ben-V2.png", PU]),
 "FF-3a": (head() + " Medium two-shot on a sage-green sofa on Valentine's evening, seen from his side at eye level, 85mm "
   f"feel, vertical frame, headroom above both heads. {BEN_LIV}; {CLARA_UP}. He sits at frame-left in three-quarter "
   "back view turned toward her, his whole head in frame; she sits at frame-right turned toward camera. An open plain white "
   "gift box rests on her lap with the lamp standing in it, printed front toward camera. His hands are just leaving the "
   "box's sides, fingers open a few centimetres from it; both her hands rest on the box's rim, and she looks down into it "
   "with curious anticipation. " + SMALL.format(who="her") + " " + CORE + " " + IN_BOX + " " + UNLIT + " " + PRINT +
   " Warm golden light from off-screen camera-right, cool blue dusk in the window behind. " + TAIL,
   [f"{RF}/LOC-LIV.png", f"{RF}/C1-Ben-V3.png", f"{RF}/C2-Clara-V1.png", PU]),
 "FF-3b": (head() + " Over-the-shoulder medium shot on a sage-green sofa on Valentine's evening, from behind his left "
   f"shoulder, eye level, 50mm, vertical frame. {BEN_LIV}; {CLARA_UP}. The back of his head and his left shoulder sit softly "
   "at the lower left edge of the frame, his whole head in frame. She faces the camera in the centre, her whole head with "
   "clear space above it, holding the lamp out toward him at arm's length, elbows almost straight, its printed front toward "
   "camera, a polite pleased smile, her head tilted a little. " + SMALL.format(who="her") + " " + CORE + " " + HELD_OUT +
   " " + UNLIT + " " + PRINT + " Warm golden light from off-screen camera-left, blue dusk behind her. " + TAIL,
   [f"{RF}/LOC-LIV.png", f"{RF}/C1-Ben-V2.png", f"{RF}/C2-Clara-V1.png", PU]),
 "FF-4a": ("Using Image 1 as the background, Image 2 as the woman's character reference and Image 3 as the lamp's "
   "structure reference, create a photograph. Close-up of the woman on a sage-green sofa on Valentine's evening, eye level, "
   "85mm, vertical frame, her face in the upper middle with space above her curls. She keeps the face, freckles, copper-red "
   "curls, cream sweater and purple scarf of Image 2, her round tortoiseshell glasses pushed up and resting in her curls. "
   "Her right hand is raised to her temple, fingertips touching the frame of the glasses in her curls; she looks down at "
   "the lamp with a polite, curious smile. Only the rounded top of the lamp rises into the bottom edge of the frame, held "
   "low at her chest. " + CORE + " " + HELD + " " + UNLIT +
   " Warm golden light from camera-right, soft fill, catchlights in her eyes. " + TAIL,
   [f"{RF}/LOC-LIV.png", f"{RF}/C2-Clara-V1.png", PU]),
 "FF-5a": (head() + " Over-the-shoulder shot from behind her right shoulder on a sage-green sofa on Valentine's evening, "
   f"slightly high, 35mm, vertical frame. {BEN_LIV}; {CLARA_ON}. The back of her head and red curls sit at the lower left of "
   "the frame, her whole head in frame. In front of her at chest height both her hands hold an unfolded blank yellow paper "
   "note flat toward the camera, her thumbs on its lower corners, the note sharp and large. The open plain white gift box "
   "with the lamp in it rests on her lap below the note, printed front toward camera. He sits beyond her on the sofa at "
   "frame-right facing her, his whole head and shoulders in frame, shoulders lifted in a sheepish shrug, a shy grin. "
   + SMALL.format(who="his") + " " + CORE + " " + IN_BOX + " " + UNLIT +
   " Warm golden light from off-screen camera-right, blue dusk window behind him. " + TAIL,
   [f"{RF}/LOC-LIV.png", f"{RF}/C1-Ben-V1.png", f"{RF}/C2-Clara-V2.png", PU]),
}

SC = f"{RF}/SC-STAND-K02.png"
JOBS.update({
 "FF-5b": (head(scale=True) + " Medium shot in a bedroom at night beside the walnut nightstand, eye level, 50mm, vertical "
   f"frame, clear space above her head. {BEN_BED}; {CLARA_BED}. She sits on the edge of the bed at frame-left, leaning "
   "toward the nightstand at frame-right, her whole head and shoulders in frame, her right index fingertip on the rear rim "
   "of the lamp's black base, her face close beside the lamp. The lamp stands on the nightstand at the same distance from "
   "camera as her face, printed front toward camera, a small blank yellow note tucked against the left side of its base. "
   "He lies in the bed behind her, softly out of focus, watching her with a smile. " + SMALL.format(who="her") + " " +
   CORE + " " + STAND + " " + UNLIT + " " + PRINT + " Warm, dim amber light from off-screen camera-left. " + TAIL,
   [f"{RF}/LOC-BED.png", f"{RF}/C1-Ben-V1.png", f"{RF}/C2-Clara-V1g.png", PU, SC]),
 "FF-5c": (head(scale=True) + " Medium shot of a couple lying in bed at night, seen from the foot of the bed at pillow "
   f"height, 50mm, vertical frame. {BEN_BED}; {CLARA_BED}. They lie on their sides face to face in profile, heads on the "
   "pillows, smiling at each other, her right hand resting on the pillow near his face, his left hand resting at her "
   "shoulder. The lamp stands on the walnut nightstand at frame-right right beside their heads, at the same distance from "
   "camera as their faces, printed front toward camera, a small blank yellow note tucked against the left side of its base. "
   + SMALL.format(who="her") + " " + CORE + " " + STAND + " " + LIT +
   " The lamp's warm glow is the main light, from frame-right, the rest of the room dim. " + TAIL,
   [f"{RF}/LOC-BED.png", f"{RF}/C1-Ben-V1.png", f"{RF}/C2-Clara-V1g.png", PL, SC]),
 "ST-5d": (head(scale=True) + " Medium close-up of a couple lying in bed at night, foreheads together on the pillows, eyes "
   f"closed, smiling, 85mm, vertical frame. {BEN_BED}; {CLARA_BED}. Their two faces fill the left and centre of the frame, "
   "her hand resting against his cheek. The lamp stands on the walnut nightstand at frame-right right beside their heads, "
   "at the same depth as their faces, printed front toward camera, a small blank yellow note tucked against "
   "the left side of its base. " + SMALL.format(who="her") + " " + CORE + " " + STAND + " " + LIT + " " + PRINT +
   " The lamp's warm glow is the main light, from frame-right, the rest of the room dim. " + TAIL,
   [f"{RF}/LOC-BED.png", f"{RF}/C1-Ben-V1.png", f"{RF}/C2-Clara-V1g.png", PL, SC]),
})


def write(n, p, refs, ar="9:16"):
    j = {"kind": "image", "model": "nano-banana-pro", "server": "business", "resolution": "2k", "aspect_ratio": ar,
         "prompt": p, "reference_images": ["@file:" + r for r in refs]}
    json.dump(j, open(os.path.join(B, n + ".json"), "w"), indent=1)
    print(n, len(p.split()), "words")


if __name__ == "__main__":
    for n in (sys.argv[1:] or JOBS):
        p, r = JOBS[n][:2]
        write(n, p, r)
