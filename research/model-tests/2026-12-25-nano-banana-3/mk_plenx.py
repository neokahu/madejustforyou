"""Round 2b: the same job on PlenxAI Nano Banana Pro 2K (servers business and vip-01), plus resuming the
interrupted BOTSD nano-banana-3 person-first job (already paid, no new charge)."""
import json, os

d = os.path.dirname(os.path.abspath(__file__))
base = json.load(open(os.path.join(d, "job-2k-a.json")))
for srv in ("business", "vip-01"):
    json.dump({"kind": "image", "model": "nano-banana-pro", "server": srv, "resolution": "2k", "aspect_ratio": "9:16",
               "prompt": base["prompt"],
               "reference_images": ["@file:product-alex-german-shepherd.png", "@file:owner-front.jpg"]},
              open(os.path.join(d, "job-nbp-plenx-%s.json" % srv), "w"), indent=1)
plenx = "python3 ~/.claude/skills/" + "plenxai/scripts/plenx.py run"
botsd = "python3 ~/.claude/skills/" + "botsd/scripts/botsd.py resume"
cmd = ("! cd %s && (%s job-nbp-plenx-business.json out-nbp-plenx-business.png > log-nbp-plenx-business.txt 2>&1 & "
       "%s job-nbp-plenx-vip-01.json out-nbp-plenx-vip-01.png > log-nbp-plenx-vip-01.txt 2>&1 & "
       "%s web_image_1798178176351_758661681227527 out-nb3-person1.png > log-nb3-person1-resume.txt 2>&1 & wait) "
       "&& tail -n1 log-nbp-plenx-*.txt log-nb3-person1-resume.txt" % (d, plenx, plenx, botsd))
open(os.path.join(d, "paste-plenx.txt"), "w").write(cmd)
print("ok")
