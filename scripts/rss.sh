#!/usr/bin/env bash
# rss.sh — fetch every RSS/Atom feed from config/profile.json -> merged JSON.
set -euo pipefail
source "$(dirname "$0")/lib.sh"
ROOT="$(repo_root)"

feeds="$(jq -r '.sources.rss.feeds[]?' "$ROOT/config/profile.json")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

i=0
while IFS= read -r feed; do
  [ -z "$feed" ] && continue
  fetch "$feed" > "$tmp/feed_$i.xml" 2>/dev/null || true
  i=$((i+1))
done <<< "$feeds"

cat "$tmp"/feed_*.xml 2>/dev/null | python3 "$ROOT/scripts/rss_parse.py"
