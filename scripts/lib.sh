#!/usr/bin/env bash
# lib.sh — shared utilities for the free-search helpers.
# Source it from other scripts: source "$(dirname "$0")/lib.sh"
set -euo pipefail

UA="Mozilla/5.0 (compatible; social-media-planner/1.0; +https://github.com/)"
MAX_TIME="${MAX_TIME:-25}"
RETRY="${RETRY:-2}"

# fetch URL [extra curl args...] -> stdout (with retry & timeout)
fetch() {
  local url="$1"; shift || true
  curl -sfL --compressed -A "$UA" --max-time "$MAX_TIME" --retry "$RETRY" --retry-delay 1 "$@" "$url"
}

# repo root (one level above scripts/)
repo_root() { cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd; }

# config/profile.json path
profile_path() { echo "$(repo_root)/config/profile.json"; }

# profile <jq-filter> -> read a value from config/profile.json (empty if missing)
profile() { jq -r "$1 // empty" "$(profile_path)" 2>/dev/null; }

# timezone offset (hours) from profile, default 0
tz_offset() { profile '.timezone.utc_offset_hours' | grep -E '^-?[0-9]+$' || echo 0; }

# now ISO in the profile timezone (fallback to UTC)
now_local() {
  local iana; iana="$(profile '.timezone.iana')"
  TZ="${iana:-UTC}" date +%Y-%m-%dT%H:%M:%S%z 2>/dev/null || date -u +%Y-%m-%dT%H:%M:%SZ
}
today_local() {
  local iana; iana="$(profile '.timezone.iana')"
  TZ="${iana:-UTC}" date +%Y-%m-%d 2>/dev/null || date -u +%Y-%m-%d
}
