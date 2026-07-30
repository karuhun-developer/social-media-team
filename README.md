# 📱 Multi-Agent Social Media Planner

An open-source, multi-agent "social media team" that generates a **daily schedule + post ideas**
across the platforms *you* choose — in *your* niche, *your* language, *your* timezone. Everything is
driven by a single config file (`config/profile.json`), so adopting it for any brand is a one-file edit.

- **Any niche, any platform.** Instagram, TikTok, YouTube, X, LinkedIn, a blog — add or remove
  platforms in config. Nothing is hardcoded.
- **Portable across AI CLIs.** One source of prompts, thin adapters for Claude Code, opencode, and
  any other CLI (via `AGENTS.md`). No vendor lock-in.
- **100% free.** Trend research uses keyless sources (Hacker News, RSS, DuckDuckGo). No paid APIs.
- **Bring your own image tool.** The system writes text image prompts you paste into your tool of
  choice (Google Flow, Midjourney, DALL·E, Ideogram, …). No image API needed.
- **On-demand.** No cron, no database — outputs are plain `plan.json` / `plan.md` files.

## 🚀 Quick start

**Claude Code**
```bash
cd ~/social-media
claude
# then type:
/daily-plan
```

**opencode**
```bash
cd ~/social-media
opencode
# pick the "producer" agent (Tab), or type: @producer make today's plan
```

**Any other CLI** → read `AGENTS.md`, then call the `producer` agent or run each role manually from
`prompts/roles/`.

Once a plan is generated, open the viewer:
```bash
python3 -m http.server 8080
# open http://localhost:8080/viewer/
```

Requirements: `curl`, `jq`, `python3` (all standard). No API keys required.

## 🧑‍🤝‍🧑 The team (7 roles)
`producer` (orchestrator) · `researcher` · `planner` · `copywriter` · `scriptwriter` ·
`image-prompt` · `editor`.

The single source of truth for behavior is `prompts/roles/*.md`. Every role reads
`config/profile.json` first, so the same prompts work for any brand.

## 🔎 Free search
```bash
bash scripts/search.sh hn "your topic"     # Hacker News
bash scripts/search.sh rss                 # RSS feeds from config/profile.json
bash scripts/search.sh ddg "your query"    # DuckDuckGo
bash scripts/search.sh all                 # merge all enabled sources
```
`all` only queries the sources you've enabled in `config/profile.json → sources`.

## 🎛️ Make it yours

Everything niche-specific lives in **`config/profile.json`**. Edit it once and the whole pipeline —
prompts, scripts, schema validation, and the viewer — follows. No code changes needed.

### `brand`
```jsonc
"brand": {
  "name": "Your Brand",
  "one_liner": "who you are + who you post for",
  "featured_topic": null,   // optional recurring self-promo topic (e.g. "our product"); null = off
  "featured_min_pct": 0     // min % of posts that should feature it; 0 = no quota
}
```
Set `featured_topic` + `featured_min_pct` (e.g. `30`) if you want a share of posts to always
promote a specific thing. Leave them `null`/`0` for a pure content account.

### `niche`
```jsonc
"niche": {
  "description": "your niche in a sentence",
  "topics": ["educational", "behind-the-scenes", "trending"],  // content pillars
  "keywords": ["core", "search", "terms"]   // seed terms for research/search
}
```

### `language`
```jsonc
"language": {
  "caption_primary":   "en",   // main caption language (any language you write in)
  "caption_secondary": null,   // optional 2nd-language caption; null = single language
  "image_prompt_language": "en" // keep "en" — image models follow English best
}
```
To write captions in, say, Indonesian with an English translation: set `caption_primary: "id"`,
`caption_secondary: "en"`.

### `timezone`
```jsonc
"timezone": { "iana": "Asia/Jakarta", "label": "WIB", "utc_offset_hours": 7 }
```
`label` is the suffix shown on post times (e.g. `19:00 WIB`); `utc_offset_hours` is used to stamp the
plan's date/time.

### `image_tool`
```jsonc
"image_tool": { "name": "Midjourney", "url": "https://www.midjourney.com" }
```
Any tool works — the system only writes a prompt for you to paste in.

### `platforms` — add / remove freely
Each platform is self-describing; adding one never touches code:
```jsonc
{
  "id": "linkedin", "label": "LinkedIn", "color": "#0A66C2",
  "formats": ["text", "image", "carousel"],
  "aspect_ratios": ["1:1", "4:5"],
  "hashtag_range": [3, 5],
  "post_times": ["08:00", "12:00"],
  "video": false,
  "requires": []              // extra fields a post on this platform must include
}
```
- `video: true` + `requires: ["video_outline","video_script"]` → posts get a full video script.
- `requires: ["youtube","video_script"]` → posts must include a `youtube` block (title/description/tags).
- Delete a platform object to stop planning for it.

### `sources` — trend research
```jsonc
"sources": {
  "hackernews": { "enabled": false, "queries": ["ai", "startups"] },
  "rss":        { "enabled": true,  "feeds": ["https://news.google.com/rss?hl=en-US&gl=US&ceid=US:en"] },
  "duckduckgo": { "enabled": true }
}
```
Swap the RSS feed(s) for ones relevant to your niche; enable Hacker News with your own queries; turn
any source on/off.

### Changing voice & behavior (the prompts)
For deeper customization, edit the role prompts — these define *how* each agent works:
- `prompts/shared/style-guide.md` — brand voice, tone, hashtag/CTA rules.
- `prompts/shared/platform-specs.md` — how platform fields are interpreted + prime-time guidance.
- `prompts/shared/output-contract.md` — the exact post JSON schema fields.
- `prompts/roles/*.md` — each agent's job (e.g. tweak `planner.md` for allocation logic,
  `copywriter.md` for caption style).

All CLI adapters (`.claude/agents/*.md`, `opencode.json`) just point at these files, so an edit here
applies everywhere.

## 📂 Structure
```
config/profile.json   # ← your single config (brand, niche, platforms, language, sources)
config/schema         # JSON Schema for plan validation
prompts/roles         # per-role system prompts (SOURCE OF TRUTH)
prompts/shared        # style-guide, platform-specs, output-contract
scripts               # free-search helpers + assemble.py
output/<date>         # research.json, plan.json, plan.md
viewer                # build-less Vue 3 UI
docs                  # PRD.md + CHANGELOG.md
.claude / opencode.json / AGENTS.md   # per-CLI adapters
```

## 📖 Key docs
- **`AGENTS.md`** — universal per-CLI entry point.
- **`docs/PRD.md`** — product scope & direction.
- **`docs/CHANGELOG.md`** — history & decisions.

## 📄 License
MIT — see `LICENSE`. Use it, fork it, ship it.
