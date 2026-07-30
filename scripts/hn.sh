#!/usr/bin/env bash
# hn.sh <query> [min_points] [days] — Hacker News via Algolia API. Gratis, tanpa key.
set -euo pipefail
source "$(dirname "$0")/lib.sh"

Q="${1:-AI}"
MINP="${2:-50}"
DAYS="${3:-3}"
since="$(TZ=UTC date -d "$DAYS days ago" +%s 2>/dev/null || echo 0)"
qenc="$(jq -rn --arg q "$Q" '$q|@uri')"

url="http://hn.algolia.com/api/v1/search_by_date?query=${qenc}&tags=story&numericFilters=points%3E${MINP},created_at_i%3E${since}&hitsPerPage=30"
resp="$(fetch "$url" || echo '{"hits":[]}')"

jq --arg q "$Q" '{
  source_type: "hackernews", query: $q,
  items: [ .hits[] | {
    title: .title,
    url: (.url // ("https://news.ycombinator.com/item?id=" + .objectID)),
    source_type: "hackernews",
    topic: "news",
    summary: ("HN: " + ((.points|tostring)) + " points, " + ((.num_comments // 0)|tostring) + " comments"),
    meta: { points: .points, comments: .num_comments, created_at: .created_at, hn: ("https://news.ycombinator.com/item?id=" + .objectID) }
  } ]
}' <<<"$resp"
