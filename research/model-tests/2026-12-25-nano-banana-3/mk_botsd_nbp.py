"""Round 3: the same held-product job on BOTSD's new nano-banana-pro (fixed 2K, 6 P), 2 runs for stability.
Compare with PlenxAI Nano Banana Pro (out-nbp-plenx-*.png), which kept both the man and the product."""
import json, os

d = os.path.dirname(os.path.abspath(__file__))
base = json.load(open(os.path.join(d, "job-2k-a.json")))
names = ["bnbp-a", "bnbp-b"]
for n in names:
    json.dump(dict(base, model="nano-banana-pro", resolution="2k"), open(os.path.join(d, "job-%s.json" % n), "w"), indent=1)
runner = "python3 ~/.claude/skills/" + "botsd/scripts/botsd.py run"
cmd = " & ".join("%s job-%s.json out-%s.png > log-%s.txt 2>&1" % (runner, n, n, n) for n in names)
open(os.path.join(d, "paste-botsd-nbp.txt"), "w").write("! cd %s && (%s & wait) && tail -n1 log-bnbp-*.txt" % (d, cmd))
print("ok")
