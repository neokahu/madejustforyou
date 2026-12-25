"""Mix the Lyria bed into the final 9:16 and 4:5 (video stream copied, audio re-mixed).
Take music/lyria-1225.mp3 (quiet 0-20 s, lifts at 20 s as the cello enters = the photo shot at 20.7 s).
Music only: the clips' own Seedance-generated audio is dropped (it carried its own music and clashed with the bed
from the first frame, owner 2026-12-25: "1st frame sound like 2 sounds from 2 clip overlapping"). Bed at -4 dB
under the story until 20.4 s, rising to full by 22 s; 0.4 s fade in, fade out over the last 1.8 s.
Mix normalised to -16 LUFS / -1.5 dBTP (house loudness for these ads).
Source: Atlas Cloud google/lyria-3.5/text-to-music, job df18f10c2bba45328a95080442794d18, $0.11, 2026-12-25.
  /usr/local/bin/python3 add_music.py
"""
import os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
MUSIC = os.path.join(HERE, "music", "lyria-1225.mp3")
TOTAL = 27.76
for fmt in ("9x16", "4x5"):
    src = os.path.join(HERE, "cuts", "PFN-C01-grandma-FINAL-%s.mp4" % fmt)
    out = os.path.join(HERE, "cuts", "PFN-C01-grandma-FINAL-%s-music.mp4" % fmt)
    vol = "volume='if(lt(t,20.4),0.631,if(lt(t,22),0.631+(t-20.4)/1.6*0.369,1))':eval=frame"
    fc = ("[1:a]atrim=0:%.2f,asetpts=PTS-STARTPTS,%s,afade=t=in:st=0:d=0.4,afade=t=out:st=%.2f:d=1.8,"
          "loudnorm=I=-16:TP=-1.5:LRA=11,volume=-2.6dB[a]") % (TOTAL, vol, TOTAL - 1.8)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", MUSIC, "-filter_complex", fc, "-map", "0:v",
                    "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", "%.2f" % TOTAL,
                    out], check=True)
    print("saved", out)
