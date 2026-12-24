# Install the key-frame swap skill (about 5 minutes)

## 1. Install the skill
```bash
mkdir -p ~/.claude/skills && unzip keyframe-swap.zip -d ~/.claude/skills/
```
Check that `~/.claude/skills/keyframe-swap/SKILL.md` exists (with its `scripts/` folder next to it).

## 2. Check the tools
- The `plenxai` and `botsd` skills, each with your own key (`PLENXAI_API_KEY`, `BOTSDPRO_TOKEN`).
- `ffmpeg`, `yt-dlp`, Python 3 with Pillow:
  ```bash
  brew install ffmpeg yt-dlp && python3 -m pip install pillow
  ```

## 3. Turn on the preflight guard
Add this to `~/.claude/settings.json` (merge it with any "hooks" you already have):
```json
{"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command",
  "command": "python3 ~/.claude/skills/keyframe-swap/scripts/preflight.py --hook"}]}]}}
```
It checks every PlenxAI/BOTSD job file before it runs and blocks one that breaks a rule (nothing is sent or paid).

## 4. Restart Claude Code
So it loads the skill and the hook.

## 5. Use it
In Claude Code, in any folder:
> Use the keyframe-swap skill to remake <video URL> with <our person / this product photo: path / a new room>

Claude follows SKILL.md step by step and stops at the 4 approval gates for you.

## What you do
- **You are the owner at the 4 approvals** (cut, cast, frames, final video): about 8-12 minutes per video. At the frames
  gate check what the guard cannot see: the product faces the person holding it, it is the same size against the head in
  every frame, the room looks like a normal home, nothing looks sharper or cleaner than the original video.
- **Have a real, sharp photo of the exact product** (≥1500 px). Without one Claude must stop and ask; it never invents
  the product.

## Updates
When the method changes you get a new `keyframe-swap.zip`: delete `~/.claude/skills/keyframe-swap/` and repeat step 1.
The hook (step 3) stays as it is.
