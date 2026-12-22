#!/usr/bin/env python3
"""Dry-check job files against the generation guard and the pipeline guard. Runs NO job.

  python3 _build/dry_check.py <job.json> [...]
Feeds the guard a PreToolUse payload for the exact command that would be run
(python3 scripts/plenx_run.py <abs job> <out> --purpose frames) and prints its verdict.
"""
import json, os, subprocess, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), *[".."] * 5))
sys.path.insert(0, os.path.join(REPO, "scripts", "pipeline"))
import pipeline  # noqa: E402

for jf in sys.argv[1:]:
    jf = os.path.abspath(jf)
    job = json.load(open(jf))
    out = "products/photofigure-figurine/ads/PFN-COUPLE-C0/frames/" + os.path.basename(jf).replace(".json", ".png")
    cmd = f"cd {REPO} && /usr/local/bin/python3 scripts/plenx_run.py {jf} {out} --purpose frames"
    payload = {"tool_name": "Bash", "tool_input": {"command": cmd}}
    r = subprocess.run([sys.executable, os.path.join(REPO, "research/scripts/generation-prompt-guard.py")],
                       input=json.dumps(payload), capture_output=True, text=True, cwd=REPO)
    _, why = pipeline.guard_job(jf, job)
    ok = r.returncode == 0 and why is None
    msg = (r.stdout + r.stderr).strip().replace("\n", " | ")[:300]
    ok = ok and "deny" not in msg.lower() and "BLOCKED" not in msg
    print(f"{'PASS' if ok else 'BLOCK'} {os.path.basename(jf)}  pipeline={why or 'ok'}  guard_rc={r.returncode} guard_out={json.loads(r.stdout)["hookSpecificOutput"].get("permissionDecisionReason","")[:900] if "deny" in r.stdout else "allow"}")
