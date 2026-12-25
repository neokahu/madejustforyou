"""Same held-product job as the Nano Banana 3 test, on BOTSD Seedream 5.5 at 2K, 3 runs (stability)."""
import json, os

d = os.path.dirname(os.path.abspath(__file__))
base = json.load(open(os.path.join(d, "job-2k-a.json")))
names = ["sd-a", "sd-b", "sd-c"]
for n in names:
    json.dump(dict(base, model="seedream-5.5", resolution="2k"), open(os.path.join(d, "job-%s.json" % n), "w"), indent=1)
runner = "python3 ~/.claude/skills/" + "botsd/scripts/botsd.py"
cmd = " & ".join("%s run job-%s.json out-%s.png > log-%s.txt 2>&1" % (runner, n, n, n) for n in names)
open(os.path.join(d, "paste-seedream.txt"), "w").write("! cd %s && (%s & wait) && tail -n1 log-sd-*.txt" % (d, cmd))
print("ok")
