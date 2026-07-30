#!/usr/bin/env bash
# search.sh — single dispatcher for all free (keyless) sources.
# Usage: search.sh {hn|rss|ddg|all} [args...]
set -euo pipefail
DIR="$(dirname "$0")"
source "$DIR/lib.sh"

cmd="${1:-}"; shift || true
case "$cmd" in
  hn)  bash "$DIR/hn.sh" "$@" ;;
  rss) bash "$DIR/rss.sh" ;;
  ddg) bash "$DIR/ddg.sh" "$@" ;;
  all)
    # Merge every source enabled in config/profile.json into one items array.
    parts=()
    if [ "$(profile '.sources.hackernews.enabled')" = "true" ]; then
      # one HN call per configured query
      while IFS= read -r q; do
        [ -z "$q" ] && continue
        parts+=("$(bash "$DIR/hn.sh" "$q")")
      done < <(profile '.sources.hackernews.queries[]?')
    fi
    if [ "$(profile '.sources.rss.enabled')" = "true" ]; then
      parts+=("$(bash "$DIR/rss.sh")")
    fi
    # DuckDuckGo needs a query; in `all` mode we seed it from niche keywords.
    if [ "$(profile '.sources.duckduckgo.enabled')" = "true" ]; then
      kw="$(profile '.niche.keywords[0]?')"
      [ -n "$kw" ] && parts+=("$(bash "$DIR/ddg.sh" "$kw")")
    fi
    if [ "${#parts[@]}" -eq 0 ]; then
      echo '{"source_type":"all","count":0,"items":[]}'
    else
      printf '%s\n' "${parts[@]}" \
        | jq -s '{ source_type:"all", count:(map(.items|length)|add), items:(map(.items)|add) }'
    fi
    ;;
  *)
    echo "usage: search.sh {hn <query> [minp] [days]|rss|ddg <query>|all}" >&2
    exit 1 ;;
esac
