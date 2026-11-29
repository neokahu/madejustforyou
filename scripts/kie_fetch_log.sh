#!/usr/bin/env bash
# After a kie CLI run: download the result and log it in the media cost ledger.
#
#   node kie-cli.mjs run <model> ... > <out.json>
#   bash scripts/kie_fetch_log.sh <out.json> <dest-file> <prompt.json> <model> <purpose> [status] [notes]
#
# Reads taskId, creditsConsumed and the first result URL from the CLI's JSON output.
set -euo pipefail
out="$1"; dest="$2"; pj="$3"; model="$4"; purpose="$5"; status="${6:-kept}"; notes="${7:-}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
read -r tid credits url < <(python3 - "$out" <<'PY'
import json, re, sys
txt = open(sys.argv[1]).read()
d = json.loads(txt[txt.index("{"):txt.rindex("}") + 1])
if d.get("state") != "success" or not d.get("urls"):
    sys.exit(f"kie job not successful: state={d.get('state')} {d.get('failMsg', '')}")
print(d["taskId"], d.get("creditsConsumed", 0), d["urls"][0])
PY
)
mkdir -p "$(dirname "$dest")"
curl -s -o "$dest" "$url"
[ -s "$dest" ] || { echo "download failed: $url" >&2; exit 1; }
cd "$ROOT"
python3 scripts/media_ledger.py log-kie "$tid" "$dest" --credits "$credits" --model "$model" \
  --prompt-file "$pj" --purpose "$purpose" --status "$status" --notes "$notes"
python3 scripts/media_ledger.py set "$tid" product_id=MJ4U-003 >/dev/null
echo "saved $dest ($credits credits, task $tid)"
