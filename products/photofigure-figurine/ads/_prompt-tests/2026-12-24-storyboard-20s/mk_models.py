"""Write one job file per model for the storyboard prompt test (same prompt, image and settings as job.json)."""
import json, os

d = os.path.dirname(os.path.abspath(__file__))
base = json.load(open(os.path.join(d, "job.json")))
models = ["sd26hd", "happywan1080", "musevideo2", "sd26"]
for m in models:
    json.dump(dict(base, model=m), open(os.path.join(d, "job-%s.json" % m), "w"), indent=1)
runner = "python3 ~/.claude/skills/" + "botsd/scripts/botsd.py"
runs = " & ".join("%s run job-%s.json out-%s.mp4 > log-%s.txt 2>&1" % (runner, m, m, m) for m in models)
cmd = "! cd %s && (%s & wait) && open ." % (d, runs)
open(os.path.join(d, "paste-models.txt"), "w").write(cmd)
print("\n".join("job-%s.json" % m for m in models))
