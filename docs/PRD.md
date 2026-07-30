# PRD — Multi-Agent Social Media Planner (Portable Across AI CLIs)

> **Anchor doc.** Read this first each new session/model to stay on track.
> Product source of truth = this file. Agent-behavior source of truth = `prompts/`.
> Runtime config source of truth = `config/profile.json`.

## 1. Summary

A multi-agent "social media team" that generates a **daily schedule + post ideas** for the platforms
listed in `config/profile.json`. Runs **on-demand** from any AI coding CLI (Claude Code, opencode, or
others via `AGENTS.md`).

All research uses **free, keyless tools** — no paid API integration. Images are **not** generated
automatically; the system produces **text image prompts** the user pastes into the image tool named in
`config/profile.json → image_tool` (Google Flow, Midjourney, DALL·E, etc.).

The whole system is **niche-agnostic**: brand, niche, platforms, language, timezone, image tool, and
sources are all defined in one config file, so anyone can adopt it by editing `config/profile.json`.

## 2. Goals & non-goals

**Goals**
- Produce a daily `plan.json` + `plan.md` with post ideas across the configured platforms.
- Be fully config-driven: no niche/platform/language hardcoded in code or prompts.
- Portable: one prompt source reused across many CLIs (no vendor lock-in).
- 100% free: research via Hacker News, RSS, DuckDuckGo (all optional/toggleable).
- Simple viewer to review + copy captions/prompts.

**Non-goals (this version)**
- No auto-posting to platforms.
- No paid image/API integration — the user generates images manually.
- No scheduler/cron — purely on-demand.
- No database — output is JSON/MD files under `output/`.

## 3. Persona & flow

**User**: any creator/brand managing their own social content, in any niche.

Flow: open CLI → call the `producer` agent (or `/daily-plan`) → pipeline runs → open the viewer →
review → copy captions to each platform + copy image prompts into the configured image tool.

## 4. Roles (7)

| Role | Job |
|------|-----|
| **producer** | On-demand orchestrator. Sequential delegation, final assembly, quality gate. |
| **researcher** | Gather material from the enabled free sources. |
| **planner** | Build `theme_of_day` + allocate posts across the configured platforms (with the optional featured-topic quota). |
| **copywriter** | Captions (primary/secondary language), hook, hashtags, CTA, video outline. |
| **scriptwriter** | Full scene-by-scene video script (shot, on-screen text, voiceover, b-roll) for video posts. |
| **image-prompt** | Text prompt for the configured image tool (not an API), aspect ratio per platform. |
| **editor** | Validate schema + language policy + check URLs + dedup. |

Behavior detail: `prompts/roles/<role>.md` (single source of truth). Each role reads
`config/profile.json` first.

## 5. Content policy

- **Language**: caption language(s) come from `config/profile.json → language`
  (`caption_primary` + optional `caption_secondary`).
- **Image prompts**: written in `image_prompt_language` (English recommended — image models follow it best).
- **Sources**: every idea needs a real source URL (no hallucination).
- **No overclaim**: no false/exaggerated product claims.

## 6. Output & contract

- `output/<YYYY-MM-DD>/research.json` — raw material + shortlist.
- `output/<YYYY-MM-DD>/plan.json` — final structured output (contract: `config/schema/daily-plan.schema.json`).
- `output/<YYYY-MM-DD>/plan.md` — human-readable render.
- `output/index.json` — date list (read by the viewer).

Post schema: see `prompts/shared/output-contract.md` + `config/schema/daily-plan.schema.json`.

## 7. Technical constraints

- Rely only on pre-installed tools: `curl`, `jq`, `python3` (stdlib), `node`, `git`.
- Search scripts must run without any API key.
- Viewer has no build step (Vue 3 via CDN); served with `python3 -m http.server`.

## 8. Success criteria

1. `bash scripts/search.sh all` returns JSON from the enabled sources.
2. The pipeline produces a `plan.json` that passes schema + config validation.
3. The same agents run from Claude Code & opencode off one prompt source.
4. The viewer shows the plan (tabs derived from the plan's platforms) with working copy buttons.
5. A brand-new user can adopt it by editing only `config/profile.json`.

## 9. References

- AGENTS.md standard: https://agents.md
- Changes: `docs/CHANGELOG.md`
