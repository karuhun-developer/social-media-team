#!/usr/bin/env bash
# ddg.sh <query...> — DuckDuckGo lite (tanpa key). Output JSON via ddg_parse.py.
set -euo pipefail
source "$(dirname "$0")/lib.sh"
ROOT="$(repo_root)"

Q="$*"
[ -z "$Q" ] && { echo '{"source_type":"duckduckgo","items":[]}'; exit 0; }

curl -sfL -A "$UA" --max-time "$MAX_TIME" \
  --data-urlencode "q=$Q" \
  "https://lite.duckduckgo.com/lite/" 2>/dev/null \
| python3 "$ROOT/scripts/ddg_parse.py" || echo '{"source_type":"duckduckgo","items":[]}'
