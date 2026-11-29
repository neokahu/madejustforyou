#!/usr/bin/env bash
# Gate C stage runs: fetch and log one finished kie CLI run per asset.
#   bash scripts/gatec_fetch.sh <K> <scratch-dir> <model> <asset>[:<prompt name>]=<save path relative to the concept media dir> [...]
# Reads <scratch-dir>/<asset>.out (CLI output), prompt <repo>/marketing/facebook-ads/MJ4U-003-C0/<K>/prompts/gatec/<asset>.json,
# saves to products/suncatcher-dog-memorial/ads/MJ4U-003-C0/<K>/<save path>, logs to the media ledger (purpose gate-c).
set -uo pipefail
K="$1"; SD="$2"; MODEL="$3"; shift 3
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
MEDIA="products/suncatcher-dog-memorial/ads/MJ4U-003-C0/$K"
PROMPTS="marketing/facebook-ads/MJ4U-003-C0/$K/prompts/gatec"
for pair in "$@"; do
  a="${pair%%=*}"; dest="$MEDIA/${pair#*=}"
  pr="$a"; case "$a" in *:*) pr="${a#*:}"; a="${a%%:*}";; esac   # label:prompt for repeated takes of one prompt
  if bash scripts/kie_fetch_log.sh "$SD/$a.out" "$dest" "$PROMPTS/$pr.json" "$MODEL" gate-c kept "$K $a" >/dev/null 2>"$SD/$a.err"; then
    tid=$(python3 -c 'import json,sys;t=open(sys.argv[1]).read();print(json.loads(t[t.index("{"):t.rindex("}")+1])["taskId"])' "$SD/$a.out")
    python3 scripts/media_ledger.py set "$tid" product_id=MJ4U-003 test_id=MJ4U-003-C0 concept="$K" >/dev/null
    echo "ok   $a -> $dest"
  else
    echo "FAIL $a: $(tail -c 300 "$SD/$a.err")"
  fi
done
