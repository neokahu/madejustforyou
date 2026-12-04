#!/usr/bin/env python3
"""Music bed from a recipe's "music_src" (owner 2026-12-04: Lyria scores replace the MJ4U-133 placeholder).
install(K, recipe_path, prep_dir): if the recipe names "music_src", K.music_path(dur) returns a WAV of that track
trimmed to dur, 50 ms fade-in, 1.5 s fade-out, two-pass loudnorm to -16 LUFS / -1.5 dBTP. Otherwise nothing changes."""
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def _make(src, dur, out):
    base = f"atrim=0:{dur},asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st={dur - 1.5}:d=1.5"
    p1 = subprocess.run(["ffmpeg", "-v", "info", "-i", str(src), "-af", base + ",loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
                         "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1).group(0))
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-af", base + "," + ln, "-ar", "48000", "-ac", "2",
                    "-c:a", "pcm_s16le", str(out)], check=True)
    return out


def install(K, recipe_path, prep_dir):
    r = json.loads(Path(recipe_path).read_text())
    src = r.get("music_src")
    if not src:
        return
    src = ROOT / src
    prep_dir = Path(prep_dir)

    def music_path(dur):
        prep_dir.mkdir(parents=True, exist_ok=True)
        out = prep_dir / f"music_{src.stem}_{dur:g}s.wav"
        if not out.exists() or out.stat().st_mtime < src.stat().st_mtime:
            _make(src, dur, out)
        return out
    K.music_path = music_path
