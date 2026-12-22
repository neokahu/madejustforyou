#!/usr/local/bin/python3
"""K02 stage-2 clip jobs (BOTSD sd25hd i2v from the gated first frame). Clip-form lock (PRODUCT-LOCK §9.6 ruling)."""
import json, os, sys
G = "products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K02/gatec"
RF = "products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0/K02/refs"
CORE = "The rose dome lamp keeps its exact size, just under head height, its base narrower than a face."
HELD = ("Held upright and level, its base resting on two cupped palms at the chest, its top below the chin, a little "
        "shorter than the forearm.")
IN_BOX = "Standing upright in the open plain white gift box, its upper half above the rim."
STAND = "Standing upright on the nightstand, the same size as in the size reference."
UNLIT = "Its lights are off; the rose shows in the room light."
LIT = "Its tiny LED lights glow warm inside the dome; the glow stays a small soft pool on nearby skin and surfaces."
PRINT = "The printed couple stays small on the front; no lettering appears on the dome."
OPEN = "Shot 1: locked camera, no zoom; keep the starting framing of @image1 with the whole lamp in view."
REAL = "Natural motion blur, visible skin texture."
KEEP2 = "Their faces, hair and clothes remain exactly as in @image1; both stay whole in frame; five fingers per hand."
KEEP1 = "His face, hair and clothes remain exactly as in @image1; he stays whole in frame; five fingers per hand."
KEEPC = "Her face, hair, glasses and clothes remain exactly as in @image1; she stays whole in frame; five fingers per hand."
J = {
 "CLIP-HA": (4, ["FF-HA.png"], " ".join([OPEN,
   "The man glances up at the woman by the window, then lowers his eyes and writes one short word on the yellow note with "
   "small pen strokes, his hand moving left to right. The woman stays at the window looking out, her glasses up in her curls.",
   REAL, CORE, IN_BOX, UNLIT, PRINT, KEEP2])),
 "CLIP-HB": (4, ["FF-HB.png"], " ".join([OPEN,
   "The woman leans in and reaches both hands toward the box, smiling, curious, her fingertips stopping at the box rim. "
   "The man holds the box steady in both hands, watching her face with a small hopeful smile.",
   REAL, CORE, IN_BOX, UNLIT, PRINT, KEEP2])),
 "CLIP-2a": (4, ["FF-2a.png"], " ".join([
   "Shot 1: slow push-in toward the woman at the window, ending about 8 percent closer, the man's shoulder staying at the left edge.",
   "The man looks up at her, then lowers his eyes and writes a short second line on the yellow note, lifting his pen hand "
   "clear of the note at the end. She turns her head from the window toward him with a small curious smile.",
   REAL, CORE, IN_BOX, UNLIT, KEEP2])),
 "CLIP-2b": (4, ["FF-2b.png"], " ".join([OPEN,
   "The man flips the striped dish towel over the open box with his right hand, covering it gently, then glances off to "
   "frame-right with a caught, playful grin.",
   REAL, CORE, IN_BOX, UNLIT, PRINT, KEEP1])),
 "CLIP-3a": (4, ["FF-3a.png"], " ".join([OPEN,
   "The woman lifts the lamp out of the box with both hands and raises it upright to her chest, its base settling on her "
   "two cupped palms, curious anticipation on her face. The man draws his hands back and leans back to watch her face, "
   "his hands coming to rest on his knees.",
   REAL, CORE, HELD, UNLIT, PRINT, KEEP2])),
 "CLIP-4a": (4, ["FF-4a.png"], " ".join([
   "Shot 1: slow push-in toward her face, ending about 10 percent closer, the top of the lamp's dome staying at the bottom edge.",
   "With her right hand she slides her round glasses down from her curls onto her nose, leans a little toward the lamp "
   "below, and her face turns from polite to surprised, then breaks into a laugh.",
   REAL, CORE, HELD, UNLIT, KEEPC.replace("glasses, ", "")])),
 "CLIP-5a": (5, ["FF-5a.png"], " ".join([OPEN,
   "The woman holds the yellow note still in both hands. The man beyond her shrugs, sheepish, then leans toward her with a shy grin.",
   REAL, CORE, IN_BOX, UNLIT, PRINT, KEEP2])),
 "CLIP-5b": (4, ["FF-5b.png", "../refs/_build/P-CLEAN-K02-LIT-tight.png"], " ".join([OPEN,
   "The woman presses her fingertip on the rim of the lamp's black base and draws her hand back; right after the press "
   "the tiny lights inside the dome come on, warm like @image2. She smiles at the lit rose; the man behind her smiles at her.",
   REAL, CORE, STAND, LIT, PRINT, KEEP2])),
}

HELD_OUT_ONE = "Held upright and level on one open palm, held out toward him at arm's length."
J["CLIP-3b"] = (4, ["FF-3b.png"], " ".join([OPEN,
   "The woman tilts her head a little to one side, admiring the lamp on her open palm with a polite, pleased smile, "
   "her arm still held out toward him. The man stays still, watching her.",
   REAL, CORE, HELD_OUT_ONE, UNLIT, PRINT, KEEP2]))
J["CLIP-5c"] = (7, ["FF-5c.png"], " ".join([
   "Shot 1: slow lateral track from left to right parallel to the bed, about 6 percent of the frame width, the lamp keeping "
   "the same distance from camera and staying whole in view at frame-right.",
   "The woman taps the tip of the man's nose with her right index finger, laughing. He tucks a curl behind her ear with "
   "his left hand, and the laugh settles into a quiet, warm smile between them.",
   REAL, CORE, STAND, LIT, PRINT, KEEP2]))

if __name__ == "__main__":
    suf = os.environ.get("SUF", "-t1")
    for n in (sys.argv[1:] or J):
        s, imgs, p = J[n]
        job = {"model": "sd25hd", "seconds": s, "ratio": "9:16", "resolution": "original", "prompt": p,
               "images": ["@file:" + (f"{G}/frames/{i}" if not i.startswith("..") else f"{RF}/_build/{i.split('/')[-1]}") for i in imgs]}
        json.dump(job, open(f"{G}/_build/{n}{suf}.json", "w"), indent=1)
        print(n + suf, len(p.split()), "words")
