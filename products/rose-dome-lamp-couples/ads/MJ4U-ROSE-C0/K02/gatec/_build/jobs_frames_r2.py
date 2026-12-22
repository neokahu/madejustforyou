#!/usr/local/bin/python3
"""K02 frame retakes r2: the t1 prompt with one documented fix per failure (see K02/05-NOTES.md, stage 1 log)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jobs_frames import JOBS, write  # noqa: E402

BOX = "a low square plain white gift box, lid off, white inside, about half as tall as the lamp,"
FIX = {
 # t1: tall display box, Ben looking into the lens, Clara's glasses on her nose
 "FF-HA": [("stands an open plain white gift box with the lamp in it, printed front toward camera.",
            f"stands {BOX} with the lamp standing in it, its printed couple facing camera."),
           ("lying flat on the counter.", "lying flat on the counter, his eyes down on the note."),
           ("her whole body in frame.", "her whole body in frame, her round glasses sitting up on top of her head in her curls.")],
 # t1: kraft shipping box, floor lamp in frame
 "FF-HB": [("holding an open plain white gift box out toward her with both hands on the box's sides.",
            f"holding {BOX} out toward her with both hands on its sides."),
           ("deep blue dusk in the window behind.", "a plain warm wall at frame-right; deep blue dusk in the window behind.")],
 # t1: tall display box hides the lamp, glasses not visible
 "FF-2a": [("An open plain white gift box with the lamp in it stands on the counter at the right edge, printed front toward camera.",
            f"At the right edge of the counter stands {BOX} with the lamp standing in it, its printed couple facing camera."),
           ("sunlight rimming her curls.", "sunlight rimming her curls, her round glasses sitting up on top of her head in her curls.")],
 # t1: looking into the lens, 1K
 "FF-2b": [("stands an open plain white gift box with the lamp in it,", f"stands {BOX} with the lamp standing in it,"),
           ("just above the box,, a playful half-grin.", "just above the box, his eyes down on the box, a playful half-grin.")],
 # t1: printed couple dropped, tall box, a ring on her right hand
 "FF-3a": [("An open plain white gift box rests on her lap with the lamp standing in it, printed front toward camera.",
            f"On her lap rests {BOX} with the lamp standing in it, its printed couple clearly facing camera."),
           ("both her hands rest on the box's rim,", "both her bare hands rest on the box's rim,")],
 # t1: held at the chest not at arm's length, 1.2x head, pendant lamp in frame, 1K
 "FF-3b": [("holding the lamp out toward him at arm's length, elbows almost straight,",
            "both arms stretched forward almost straight, holding the lamp out toward him at arm's length,"),
           ("The lamp is small: its height is about two thirds of her head height.",
            "The lamp is small: its height is about half of her head height."),
           ("blue dusk behind her.", "a plain warm wall behind her.")],
 # t1: whole dome in frame at 1.24x head (caption zone and size fail)
 "FF-4a": [("Only the rounded top of the lamp rises into the bottom edge of the frame, held low at her chest.",
            "The frame ends at her collarbones: she holds the lamp low below the frame edge, only the top curve of its "
            "clear dome and the purple rose peeking up at the very bottom edge.")],
 # t1: lamp drawn as a plain cloche (no printed couple, no black base), kraft box
 "FF-5a": [("The open plain white gift box with the lamp in it rests on her lap below the note, printed front toward camera.",
            f"On her lap below the note rests {BOX} with the lamp standing in it on its black base, its printed couple "
            "clearly facing camera.")],
}

if __name__ == "__main__":
    suf = os.environ.get("SUF", "-r2")
    for n in (sys.argv[1:] or FIX):
        p, r = JOBS[n][:2]
        for a, b in FIX[n]:
            assert a in p, (n, a[:50])
            p = p.replace(a, b)
        write(n + suf, p, r)
