---
name: free-search
description: Gather content material from free, keyless sources (Hacker News, RSS, DuckDuckGo). Use when you need trend/topic research for post ideas.
---
# Skill: Free Search

Collect material from free sources via the `scripts/search.sh` dispatcher. All output is JSON.
Which sources run — and their feeds/queries — is defined in `config/profile.json` under `sources`.

## Usage
```bash
bash scripts/search.sh hn "your topic" 50 3   # HN: query, min_points, last N days
bash scripts/search.sh rss                     # feeds from config/profile.json
bash scripts/search.sh ddg "your search"       # DuckDuckGo lite
bash scripts/search.sh all                      # merge every source enabled in profile.json
```

## Output
`{ source_type, count, items: [ { title, url, source_type, topic, summary, meta } ] }`

## Tips
- Enable/disable sources and set RSS feeds + HN queries in `config/profile.json` → `sources`.
- Filter/curate with `jq`, e.g. newest first: `... | jq '.items | sort_by(.meta.created_at) | reverse'`.
- If one source fails (rate limit/timeout), the others still run.
- You may also use your CLI's built-in `WebSearch`/`WebFetch` if available, but don't depend on it.
