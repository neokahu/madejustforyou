#!/usr/bin/env python3
"""K06 arm A built fully on PlenxAI (2026-12-01): same timeline, captions, shot 4, end card and music as the kie
rough cut (gatec/rough_k06.py, which this reuses), with the PlenxAI frames/clips swapped in via plenx-recipe.json.
Output: gatec/cuts/K06-A-plenx.mp4.

  PY=~/.local/share/rea-video/.venv/bin/python3
  [PLENX_RECIPE=plenx-recipe-35s.json] $PY marketing/facebook-ads/MJ4U-003-C0/K06/plenx-build/rough_k06_plenx.py build|check|contact|preview A <frames...>
"""
import importlib.util, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("rough_k06", HERE.parent / "gatec/rough_k06.py")
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
K = R.K
# PLENX_RECIPE=plenx-recipe-35s.json selects the 35 s re-time (owner, 2026-12-01: "scenes change too fast")
RECIPE = HERE / os.environ.get("PLENX_RECIPE", "plenx-recipe.json")
K.out_name = lambda r, arm: R.CUTS / f"K06-{arm['id']}-{r['version']}.mp4"
# per-card caption zones (TOP / LOWER, never over a face or the suncatcher), owner 2026-12-03
_cz = importlib.util.spec_from_file_location("caption_zones", R.ROOT / "marketing/facebook-ads/MJ4U-003-C0/caption_zones.py")
CZ = importlib.util.module_from_spec(_cz); _cz.loader.exec_module(CZ); CZ.install(K)


def music_path(dur):
    """25 s: the round's placeholder bed. Other lengths: that bed looped once with a 2 s crossfade, cut to length,
    1.5 s fade out (still a placeholder)."""
    if abs(dur - 25.0) < 1e-6:
        return R.MUSIC
    out = R.PREP / f"music_placeholder_{dur:g}s.wav"
    if not out.exists():
        import subprocess
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(R.MUSIC), "-i", str(R.MUSIC), "-filter_complex",
                        f"[1]atrim=start=4,asetpts=PTS-STARTPTS[b];[0][b]acrossfade=d=2[m];"
                        f"[m]atrim=0:{dur},afade=t=out:st={dur - 1.5}:d=1.5", "-ar", "48000", "-ac", "2",
                        "-c:a", "pcm_s16le", str(out)], check=True)
    return out


K.music_path = music_path

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "-h"
    if cmd == "build":
        K.build(RECIPE)
    elif cmd == "preview":
        d = Path(os.environ.get("ROUGH_PREVIEW_DIR", "/tmp/rough-preview")); d.mkdir(parents=True, exist_ok=True)
        K.build(RECIPE, [sys.argv[2]], [int(x) for x in sys.argv[3:]], preview_dir=d)
        print("preview frames in", d)
    elif cmd == "check":
        K.check(RECIPE)
    elif cmd == "contact":
        R.RECIPE = RECIPE
        R.contact_per_shot()
        K.contact(RECIPE)
    else:
        print(__doc__)
