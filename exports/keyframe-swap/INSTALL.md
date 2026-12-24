# Install the key-frame swap skill (2 minutes)

1. Copy this folder to `~/.claude/skills/keyframe-swap/` (so `~/.claude/skills/keyframe-swap/SKILL.md` exists).
2. You need: the `plenxai` and `botsd` skills with their keys, `ffmpeg`, `yt-dlp`, Python 3 with Pillow
   (`python3 -m pip install pillow`).
3. Start Claude Code in any folder and say: "Use the keyframe-swap skill to remake <video URL> with <our person / our
   product photo / a new room>". Claude follows SKILL.md step by step and stops at the 4 approval gates for you.

Your job is the 4 approvals (cut, cast, frames, final video): about 8-12 minutes per video. Check at the frames gate:
the product is the same size against the head in every frame, the room looks like a normal home, nothing looks sharper
or cleaner than the original video.
