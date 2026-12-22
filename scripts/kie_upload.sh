#!/usr/bin/env bash
# Upload local files to kie.ai's temporary file store and print one public URL per file.
# Use the URLs as reference images in a kie `run --input`. kie deletes uploads after 24 h.
#
#   bash scripts/kie_upload.sh <file> [<file> ...]
#   -> prints "<file>\t<downloadUrl>" per line
#
# Reads KIE_AI_API_KEY from ~/.global-keys.env without printing it. Uploads cost nothing.
set -euo pipefail

KEY="$(grep -E '^KIE_AI_API_KEY=' "$HOME/.global-keys.env" | head -1 | cut -d= -f2- | tr -d '"'"'"' \r')"
[ -n "$KEY" ] || { echo "KIE_AI_API_KEY not found in ~/.global-keys.env" >&2; exit 1; }
[ $# -ge 1 ] || { echo "usage: $0 <file> [<file> ...]" >&2; exit 2; }

for f in "$@"; do
  [ -f "$f" ] || { echo "missing: $f" >&2; exit 1; }
  # KIE_UPLOAD_KEEPNAME=1 keeps the plain file name, so the URL basename matches the shotlist.json "refs" entry
  # (the pipeline guard checks reference basenames).
  if [ "${KIE_UPLOAD_KEEPNAME:-0}" = 1 ]; then name="$(basename "$f")"; else name="$(date +%s)-$(basename "$f")"; fi
  resp="$(curl -s -X POST 'https://kieai.redpandaai.co/api/file-stream-upload' \
    -H "Authorization: Bearer $KEY" \
    -F "file=@$f" -F "uploadPath=images/mj4u-refs" -F "fileName=$name")"
  url="$(printf '%s' "$resp" | python3 -c 'import sys,json; d=json.load(sys.stdin); print(d["data"]["downloadUrl"] if d.get("success") else "")' 2>/dev/null || true)"
  [ -n "$url" ] || { echo "upload failed for $f: $(printf '%s' "$resp" | head -c 300)" >&2; exit 1; }
  printf '%s\t%s\n' "$f" "$url"
done
