"""Round 2: (a) the same job on kie.ai Nano Banana Pro 2K; (b) Nano Banana 3 2K with the person as Image 1."""
import json, os

d = os.path.dirname(os.path.abspath(__file__))
base = json.load(open(os.path.join(d, "job-2k-a.json")))
P = base["prompt"]

# (a) kie.ai Nano Banana Pro: identical prompt and reference order
json.dump({"kind": "image", "model": "nano-banana-pro", "shot": "NB-TEST",
           "input": {"prompt": P, "image_input": ["@file:product-alex-german-shepherd.png", "@file:owner-front.jpg"],
                     "aspect_ratio": "9:16", "resolution": "2K", "output_format": "png"}},
          open(os.path.join(d, "job-nbp-kie.json"), "w"), indent=1)

# (b) Nano Banana 3: person first, product second; prompt names swapped to match
P2 = (P.replace("Using Image 1 as the exact suncatcher panel and Image 2 as the man",
                "Using Image 1 as the man, exactly this person (his face, glasses, white beard and hair), and Image 2 as the exact suncatcher panel")
       .replace("the man from Image 2", "the man from Image 1")
       .replace("panel from \"\n    \"Image 1", "panel from Image 2")
       .replace("suncatcher panel from Image 1", "suncatcher panel from Image 2")
       .replace("name exactly as in Image 1", "name exactly as in Image 2"))
json.dump(dict(base, prompt=P2, images=["@file:owner-front.jpg", "@file:product-alex-german-shepherd.png"]),
          open(os.path.join(d, "job-nb3-person1.json"), "w"), indent=1)
print(P2)

botsd = "python3 ~/.claude/skills/" + "botsd/scripts/botsd.py run"
kie = "python3 /Users/neovh34/Desktop/projects-restored/worktree/madejustforyou/video-ads/scripts/" + "kie_run.py run"
cmd = ("! cd %s && (%s job-nbp-kie.json out-nbp-kie.png > log-nbp-kie.txt 2>&1 & "
       "%s job-nb3-person1.json out-nb3-person1.png > log-nb3-person1.txt 2>&1 & wait) "
       "&& tail -n1 log-nbp-kie.txt log-nb3-person1.txt" % (d, kie, botsd))
open(os.path.join(d, "paste-round2.txt"), "w").write(cmd)
