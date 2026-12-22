#!/usr/bin/env bash
# verify.sh: the one command that proves the repo is in a good state. Run before saying "done".
# Exit 0 = pass. Stops at the first failing layer. Read-only: no Meta calls, no reports, no writes.
# Usage: bash scripts/verify.sh
set -euo pipefail
cd "$(dirname "$0")/.."

step() { printf '\n== %s\n' "$1"; }
fail() { printf '\nVERIFY FAILED: %s\n' "$1" >&2; exit 1; }

# Layer 1: static checks
step "Layer 1: rules (harness-rules.json)"
python3 scripts/check-rules.py || fail "rule check (fix the hits listed above)"

step "Layer 1: nothing that belongs on Drive or in a keychain is tracked by git"
media=$(git ls-files | grep -iE '\.(png|jpe?g|webp|gif|psd|mp4|mov|webm|mp3|wav|m4a|pdf|zip|ttf|otf|woff2?|heic|ai)$' || true)
[[ -z "$media" ]] || fail "media is tracked (back it up with scripts/backup-media.sh and untrack it):
$media"
secrets=$(git ls-files | grep -E '(^|/)\.env(\.|$)' | grep -vE '\.(example|sample|template)$' || true)
[[ -z "$secrets" ]] || fail "secret files are tracked: $secrets"
echo "ok"

step "Layer 1: every Python script parses"
python3 - <<'PY' || fail "Python syntax errors (listed above)"
import ast, pathlib, subprocess, sys
files = subprocess.run(["git", "ls-files", "*.py"], capture_output=True, text=True, check=True).stdout.split()
bad = 0
for f in files:
    try:
        ast.parse(pathlib.Path(f).read_text(encoding="utf-8"), filename=f)
    except SyntaxError as e:
        print(f"  {f}:{e.lineno}: {e.msg}"); bad += 1
print(f"ok: {len(files) - bad}/{len(files)} files parse")
sys.exit(1 if bad else 0)
PY

# Layer 2: behaviour
step "Layer 2: FB-ads engine (economics, kill/keep/scale verdicts)"
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s marketing/facebook-ads/engine/tests 2>&1 | tail -3
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s marketing/facebook-ads/engine/tests >/dev/null 2>&1 || fail "engine tests"

step "Layer 2: generation prompt guard still blocks a known-bad prompt"
guard=research/scripts/generation-prompt-guard.py
bad='{"tool_name":"mcp__kie-ai__seedance_2_video","tool_input":{"prompt":"a woman holds the gift and smiles and turns and the camera zooms and pans while flowers bloom"}}'
echo "$bad" | python3 "$guard" | grep -q '"permissionDecision": "deny"' || fail "guard did not block a prompt with no named shots and no constraint"
other='{"tool_name":"Read","tool_input":{"file_path":"x"}}'
[[ -z "$(echo "$other" | python3 "$guard")" ]] || fail "guard reacted to a non-generation tool"
# Routes added 2026-11-27 (were unguarded): Unifically MCP and the kie CLI via Bash.
unif='{"tool_name":"mcp__unifically__generate_video","tool_input":{"prompt":"a woman holds the gift and smiles and turns and the camera zooms"}}'
echo "$unif" | python3 "$guard" | grep -q '"permissionDecision": "deny"' || fail "guard did not block a bad Unifically video prompt"
kie='{"tool_name":"Bash","tool_input":{"command":"node kie-cli.mjs run minimax-h3/image-to-video --input '"'"'{\"prompt\":\"a woman holds the gift and smiles and turns\"}'"'"'"}}'
echo "$kie" | python3 "$guard" | grep -q '"permissionDecision": "deny"' || fail "guard did not block a bad kie CLI video prompt"
kievar='{"tool_name":"Bash","tool_input":{"command":"node kie-cli.mjs run bytedance/seedance-2-mini --input \"$J\""}}'
echo "$kievar" | python3 "$guard" | grep -q 'UNREADABLE' || fail "guard let an unreadable kie CLI prompt through"
multi='{"tool_name":"Bash","tool_input":{"command":"node kie-cli.mjs run nano-banana-pro --prompt \"Using Image 1 as the style reference, a red barn.\" & node kie-cli.mjs run nano-banana-pro --prompt \"a barn\""}}'
echo "$multi" | python3 "$guard" | grep -q 'MULTI' || fail "guard let a second kie call in one command through unchecked"
plain='{"tool_name":"Bash","tool_input":{"command":"git status && node kie-cli.mjs list --q h3"}}'
[[ -z "$(echo "$plain" | python3 "$guard")" ]] || fail "guard reacted to a non-generation Bash command"
# BOTSD route added 2026-12-18 (K21 clips went out unchecked): botsd.py run <job.json>.
bjob="$(mktemp -d)/job.json"
echo '{"model":"sd25hd","seconds":4,"prompt":"a woman holds the gift and smiles and turns and the camera zooms"}' > "$bjob"
botsd='{"tool_name":"Bash","tool_input":{"command":"python3 ~/.claude/skills/botsd/scripts/botsd.py run '"$bjob"' out.mp4"}}'
echo "$botsd" | python3 "$guard" | grep -q '"permissionDecision": "deny"' || fail "guard did not block a bad BOTSD video prompt"
echo "ok: blocks bad prompts on TopView/Atlas/kie MCP, Unifically, the kie CLI, PlenxAI and BOTSD job files; ignores other tools"

step "Layer 2: video pipeline (stage checks, guard refuses every route outside the allowed stage)"
python3 scripts/pipeline/pipeline.py selftest || fail "pipeline selftest"

step "Layer 2: waste report counts rejected jobs as waste (CLAUDE.md frame-gate rule)"
wl="$(mktemp -d)/ledger.csv"
printf 'test_id,concept,media_type,status,charge_status,price_usd\nT,K01,video,keeper,charged,0.20\nT,K01,video,rejected,charged,0.20\nT,K01,video,failed-refunded,refunded,0.20\nT,K01,image,rejected,charged,0.01\n' > "$wl"
python3 scripts/waste_report.py T --ledger "$wl" | grep -q "K01      TOTAL      3     0.41         2     0.21      51%" || fail "waste_report.py miscounts cost or waste"
echo "ok: waste report"

printf '\nVERIFY PASSED\n'
