"""Laughing-man PhotoFigure ad: the 12 s remake + the brand end card (layout A from the grandma ad, this ad's own
caricature figure, the site headline as tagline). Owner 2026-12-25: "never put signature text over like that. build
the final frame similar to man with the dog." Edit only, no generation.
  /usr/local/bin/python3 tt_build.py   -> cuts/ENDCARD-TT.png, cuts/PFN-TT-laughing-man-9x16.mp4
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "PFN-C01-V2V"))
import endcard as E

E.FIG = os.path.join(HERE, "refs", "FIG-CARIC-cutout.png")
SRC = os.path.join(HERE, "cuts", "BwT3qFjqOaDRObppoFZpwQveS714lqiQCiNUEXSu.mp4")
CARD = os.path.join(HERE, "cuts", "ENDCARD-TT.png")
OUT = os.path.join(HERE, "cuts", "PFN-TT-laughing-man-9x16.mp4")
BODY, X, CARD_LEN = 12.06, 0.5, 3.5

E.card("Your photo, turned into them.", "Make yours", (30, 37, 37), True).save(CARD)
off = BODY - X
zp = "scale=1188:2112,zoompan=z='min(1+0.0009*on,1.09)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=105:s=1080x1920:fps=30"
fc = ("[0:v]fps=30,scale=1080:1920:flags=lanczos,format=yuv420p,setpts=PTS-STARTPTS,settb=1/30[a];"
      "[1:v]%s,format=yuv420p,setpts=PTS-STARTPTS,settb=1/30[c];"
      "[a][c]xfade=transition=fade:duration=%.2f:offset=%.2f[v];"
      "[0:a]afade=t=out:st=%.2f:d=0.8,apad=whole_dur=%.2f[au]") % (zp, X, off, off - 0.3, off + CARD_LEN)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-loop", "1", "-t", str(CARD_LEN), "-i", CARD,
                "-filter_complex", fc, "-map", "[v]", "-map", "[au]", "-t", "%.2f" % (off + CARD_LEN),
                "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", OUT], check=True)
print("saved", OUT, "%.2f s" % (off + CARD_LEN))
