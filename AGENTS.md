# AGENTS.md — Multi-Agent Social Media Planner

> Universal entry point ([agents.md](https://agents.md) standard). Works with any CLI: opencode,
> Gemini CLI, Aider, Cursor, etc. For Claude Code, see `.claude/`.
> **Read `config/profile.json` first — it defines the brand, niche, platforms, language, timezone,
> image tool, and sources.** Product scope: `docs/PRD.md`. Changes: `docs/CHANGELOG.md`.

## What this is
A multi-agent system that generates a **daily schedule + post ideas** for whatever platforms are
listed in `config/profile.json`. It runs **on-demand**, is **100% free** (keyless search), and does
**not** generate images — it outputs **text image prompts** you paste into the image tool named in
`config/profile.json → image_tool`.

## How to run (on-demand)
1. Call the **producer** agent. If your CLI has no sub-agents, run each role in order yourself
   (see `prompts/roles/*.md`).
2. Pipeline: **researcher → planner → copywriter → scriptwriter → image-prompt → editor**.
3. Assembly: `python3 scripts/assemble.py --date <YYYY-MM-DD>`.
4. Review: `python3 -m http.server 8080` then open `http://localhost:8080/viewer/`.

## Roles (source of truth = `prompts/roles/*.md`)
| Agent | Spec | Job |
|-------|------|-----|
| producer | `prompts/roles/producer.md` | Orchestrator + assembly + quality gate |
| researcher | `prompts/roles/researcher.md` | Gather trends from the enabled free sources |
| planner | `prompts/roles/planner.md` | theme_of_day + allocate posts across configured platforms |
| copywriter | `prompts/roles/copywriter.md` | Captions, hook, hashtags, outline |
| scriptwriter | `prompts/roles/scriptwriter.md` | Full scene-by-scene script for video posts |
| image-prompt | `prompts/roles/image-prompt.md` | Text image prompt for the configured tool |
| editor | `prompts/roles/editor.md` | Validate schema + language policy + sources |

Shared rules (every agent must read): `prompts/shared/style-guide.md`,
`prompts/shared/platform-specs.md`, `prompts/shared/output-contract.md`.

## Free search (no API key)
```bash
bash scripts/search.sh hn "your topic"     # Hacker News
bash scripts/search.sh rss                 # RSS feeds from config/profile.json
bash scripts/search.sh ddg "your query"    # DuckDuckGo
bash scripts/search.sh all                 # merge all enabled sources
```
Requires: `curl`, `jq`, `python3`. `all` only queries sources enabled in `config/profile.json`.

## Output
- `output/<date>/research.json` — raw material + shortlist (researcher).
- `output/<date>/plan.draft.json` — accumulating draft (planner → editor).
- `output/<date>/plan.json` + `plan.md` — final (assemble.py). Schema: `config/schema/daily-plan.schema.json`.
- `output/index.json` — date list (viewer).

## Per-CLI notes
- **opencode**: agents defined in `opencode.json` (`{file:}` includes the prompt). Command `/daily-plan`.
- **Gemini CLI**: set `.gemini/settings.json` → `{"context":{"fileName":"AGENTS.md"}}` so this file loads.
- **Aider**: `.aider.conf.yml` → `read: AGENTS.md`.
- **Claude Code**: `.claude/agents/*.md` + the `/daily-plan` command.

## Content & language
All content settings come from `config/profile.json`: caption language(s), platforms, hashtags,
timezone, and image tool. No overclaiming; every post must cite a real source URL. Voice details:
`prompts/shared/style-guide.md`.
