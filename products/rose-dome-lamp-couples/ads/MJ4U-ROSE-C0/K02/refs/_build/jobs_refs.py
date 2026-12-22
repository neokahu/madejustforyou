#!/usr/local/bin/python3
"""K02 stage-1 reference jobs (PlenxAI nano-banana-pro 2K). Writes one job JSON per asset next to this file."""
import json, os

K = "products/rose-dome-lamp-couples/ads/MJ4U-ROSE-C0"
B = f"{K}/K02/refs/_build"
CORE = ("The rose dome lamp from the reference: a small clear dome on a round black base, an amethyst purple rose "
        "inside, 21 cm tall, just under head height, its base narrower than a face.")
PRINT = "The printed couple stays small on the front; no lettering appears on the dome."
UNLIT = "Its lights are off; the rose shows in the room light."

COUPLE = ("Restyle only the small printed 3D-cartoon couple on the front of the dome. Keep their pose exactly: the man "
          "carries the woman in front of him, her legs around his waist, her arms around his neck, kissing. The man "
          "becomes light-skinned with short sandy-blond hair and a clean-shaven face, in his grey t-shirt and blue "
          "jeans. The woman becomes light-skinned with shoulder-length bright copper-red curly hair, clearly visible "
          "round tortoiseshell glasses on her nose, and a purple top with her blue denim shorts. Keep the same soft "
          "cartoon 3D figurine style and the same size and position on the dome. Recolour the rose petals to a deep "
          "amethyst purple, same rose shape and petals. Keep everything else exactly as in Image 1: the dome, the black "
          "base, the gold leaves, the dark leaf, the small heart flecks, the LED wire, the light, the background and the "
          "framing. " + PRINT)

def img(name, prompt, refs=(), ar="9:16"):
    j = {"kind": "image", "model": "nano-banana-pro", "server": "business", "resolution": "2k",
         "aspect_ratio": ar, "prompt": prompt}
    if refs:
        j["reference_images"] = ["@file:" + r for r in refs]
    json.dump(j, open(os.path.join(B, name + ".json"), "w"), indent=1)
    print(name, len(prompt.split()), "words")

PORTRAIT_TAIL = ("Plain warm-grey studio backdrop. Soft window light from camera-left, gentle fill, small catchlights, "
                 "natural skin texture with visible pores, 85mm lens, sharp focus on the eyes, true-to-life colour, the "
                 "look of a real candid portrait, not a model shoot.")

JOBS = {
 "P-CLEAN-K02-UNLIT": ("Using Image 1 as the base image and the product structure reference, edit it. " + COUPLE,
                       [f"{K}/K21/refs/product/P-CLEAN-UNLIT.png"], "4:5"),
 "P-CLEAN-K02-LIT": ("Using Image 1 as the base image and the product structure reference, edit it. " + COUPLE,
                     [f"{K}/K21/refs/product/P-CLEAN-LIT.png"], "4:5"),
 "C1-Ben-V1": ("Photorealistic head-and-shoulders portrait photograph of a slim man about 31 years old, light skin, short "
               "sandy-blond hair with a neat side part, a clean-shaven face, light grey-blue eyes, a small amused smile. He "
               "wears a dark-green button shirt, top button open. He faces the camera straight on, head and shoulders "
               "centred with space above his head, his arms resting at his sides below the frame edge. " + PORTRAIT_TAIL,
               [], "3:4"),
 "C2-Clara-V1": ("Photorealistic head-and-shoulders portrait photograph of a woman about 30 years old, light skin with a few "
                 "freckles across her nose, shoulder-length copper-red curly hair, round tortoiseshell glasses pushed up "
                 "and resting in her curls on top of her head, green-hazel eyes, a warm smile. She wears a cream knit "
                 "sweater with a soft purple scarf loosely around her neck. She faces the camera straight on, head and "
                 "shoulders centred with space above her head, her arms resting at her sides below the frame edge. "
                 + PORTRAIT_TAIL, [], "3:4"),
 "LOC-KIT": ("Photorealistic interior photograph of an empty bright kitchen on a sunny morning, vertical frame, eye level, "
             "35mm lens. A pale-wood counter runs across the lower part of the frame, bare and clean, a plain striped "
             "dish towel folded at its left end. White square wall tiles behind it, plain white cabinets above. At "
             "frame-right a big window with thin white frames fills the right wall, bright daylight pouring in across "
             "the counter, soft shadows falling toward camera-left. A small green herb pot on the sill. Fresh, airy, "
             "homely mood, plain surfaces with bare walls, natural textures, true-to-life colour, the look of a real home "
             "photo.", [], "9:16"),
 "LOC-LIV": ("Photorealistic interior photograph of an empty, cosy living room in the early evening, vertical frame, eye "
             "level at seated height, 35mm lens. A sage-green velvet three-seat sofa faces the camera in the middle of "
             "the frame, two plain cream cushions on it, a soft knitted throw over one arm. Behind the sofa a large window "
             "shows a deep blue dusk sky. Warm golden tungsten light falls on the sofa from an off-screen source at "
             "camera-right, the room otherwise dim, a gentle warm-cool contrast. A low wooden coffee table edge in the "
             "near foreground. Plain walls with bare surfaces, natural textures, true-to-life colour, the look of a real "
             "home photo.", [], "9:16"),
 "LOC-BED": ("Photorealistic interior photograph of an empty bedroom at night, vertical frame, seen from the foot of the "
             "bed at eye level, 35mm lens. A double bed with cream linen bedding and two pillows against a warm "
             "taupe wall. A walnut nightstand with one drawer stands at frame-right beside the bed, its wide top bare and "
             "clear. Warm, dim amber light from an off-screen source at camera-left, deep soft shadows, the room "
             "intimate and quiet, warm tones throughout. Plain walls with bare surfaces, natural textures, true-to-life "
             "colour, the look of a real home photo.", [], "9:16"),
}


# ---- round 2: views, retakes ----
R2 = f"{K}/K02/refs"
def view(who, desc, side):
    return ("Using Image 1 as the character reference, create a new photorealistic head-and-shoulders portrait photograph "
            f"of exactly the same person: the {who} from Image 1, same face, same age, same skin tone, {desc}. Keep the "
            "face, hair and clothes identical to Image 1. Pose: three-quarter view, the face and nose turned toward the "
            f"{side} edge of the image, eyes following the nose direction, a relaxed slight smile, head and shoulders centred "
            "with space above the head, the arms resting at the sides below the frame edge. Plain warm-grey studio backdrop, "
            "soft window light from camera-left, gentle fill, small catchlights, natural skin texture with visible pores, "
            "85mm lens, true-to-life colour.")
BEN = "same short sandy-blond side-parted hair, same clean-shaven face, same dark-green button shirt"
CLARA = ("same shoulder-length copper-red curls, same freckles, same round tortoiseshell glasses resting up in her curls, "
         "same cream sweater and purple scarf")
JOBS.update({
 "C1-Ben-V2": (view("man", BEN, "left"), [f"{R2}/C1-Ben-V1.png"], "3:4"),
 "C1-Ben-V3": (view("man", BEN, "right"), [f"{R2}/C1-Ben-V1.png"], "3:4"),
 "C2-Clara-V2": (view("woman", CLARA, "left"), [f"{R2}/C2-Clara-V1.png"], "3:4"),
 "C2-Clara-V3": (view("woman", CLARA, "right"), [f"{R2}/C2-Clara-V1.png"], "3:4"),
 "C2-Clara-V1g": ("Using Image 1 as the base image and character reference, edit it: the woman now wears her round "
                  "tortoiseshell glasses on her nose, resting on her ears, the same glasses that were up in her curls; her "
                  "curls fall free on top of her head. Keep her face, freckles, smile, red curls, cream sweater, purple scarf, "
                  "the backdrop, the light and the framing exactly as in Image 1.", [f"{R2}/C2-Clara-V1.png"], "3:4"),
 "P-CLEAN-K02-UNLIT-r2": ("Using Image 1 as the base image, edit only the small printed man's face on the front of the "
                          "dome: he is clean-shaven, a smooth bare chin and jaw, same sandy-blond hair and kissing pose. Keep "
                          "everything else exactly as in Image 1: the woman, the amethyst rose, the dome, the base, the "
                          "leaves, the hearts, the light and the framing. " + PRINT,
                          [f"{R2}/product/P-CLEAN-K02-UNLIT.png"], "4:5"),
 "LOC-LIV-r2": ("Using Image 1 as the base image, edit it: remove the floor lamp at the right edge of the room and continue "
                "the plain warm wall and floor where it stood. The warm golden light still falls on the sofa from an "
                "off-screen source at camera-right. Keep the sage-green sofa, cushions, throw, the blue dusk window, the "
                "coffee table edge and the framing exactly as in Image 1.", [f"{R2}/LOC-LIV.png"], "9:16"),
 "LOC-BED-r2": ("Photorealistic interior photograph of an empty bedroom at night, vertical frame, seen from the foot of the "
                "bed at eye level, 35mm lens. A double bed with cream linen bedding and two pillows against a warm taupe "
                "wall fills the left two thirds of the frame. A walnut nightstand with one drawer stands fully in frame in "
                "the right third, beside the head of the bed, its wide top bare and clear at mattress height. Warm, dim "
                "amber light from an off-screen source at camera-left, deep soft shadows, the room intimate and quiet, warm "
                "tones throughout. Plain walls with bare surfaces, natural textures, true-to-life colour, the look of a real "
                "home photo.", [], "9:16"),
})


JOBS["PLATE-SC-STAND"] = ("Using Image 1 as the background and furniture reference, create a photograph of the walnut "
  "nightstand beside the bed in Image 1, seen square-on at nightstand-top height at night, vertical frame, 50mm lens. The "
  "nightstand's wide walnut top runs across the frame and fills about 85 percent of the frame width, its front edge in the "
  "lower third, its drawer below. A plain white ceramic mug stands at the left end of the top; the rest of the top is bare "
  "clean walnut. Behind it the warm taupe wall and the edge of the cream linen bed. Warm, dim amber light from camera-left, "
  "a soft shadow of the mug on the walnut. True-to-life colour, the look of a real home photo.", [f"{R2}/LOC-BED.png"], "9:16")

if __name__ == "__main__":
    import sys
    for n in (sys.argv[1:] or JOBS):
        p, r, a = JOBS[n]
        img(n, p, r, a)
