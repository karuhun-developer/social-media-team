# Changelog

All notable changes are recorded here. Format inspired by
[Keep a Changelog](https://keepachangelog.com/).

> **Cross-session note**: if you (AI or human) continue in a new session/model, read `docs/PRD.md`
> first, then the `[Unreleased]` section below for current status.

## [Unreleased]

### Changed — Generalized into an open-source, niche-agnostic template
- **Single config drives everything**: new `config/profile.json` defines brand, niche, platforms
  (add/remove freely, each with its own specs), language, timezone, image tool, and sources.
  Prompts, scripts, schema validation, and the viewer all read it. Replaces the old
  `config/sources.json` (deleted).
- **Repo language → English**; all docs, prompts, and adapters rewritten to be niche-agnostic.
  Caption language stays user-configurable via `language.caption_primary` / `caption_secondary`.
- **Removed GitHub org scanning entirely**: deleted `scripts/gh_org_repos.sh` and the
  `github-org-scan` skill; `search.sh` dropped the `github-org` mode. Research now uses the enabled
  free sources (Hacker News, RSS, DuckDuckGo) from `config/profile.json`.
- **Schema loosened** (`config/schema/daily-plan.schema.json`): `platform`/`topic` are free strings
  (platform validated against config in `assemble.py`); post-time label is optional; fields renamed
  `caption_id`→`caption_primary`, `caption_en`→`caption_secondary`,
  `voiceover_id`→`voiceover_primary`, `voiceover_en`→`voiceover_secondary`.
- **`assemble.py`** reads `config/profile.json` for platforms, per-platform `requires`/`video` rules,
  timezone, image tool, and language policy — no hardcoded platform/niche literals. Platform-membership
  validation always runs (even when `jsonschema` is installed).
- **Viewer** is data-driven: platform tabs derived from the plan's posts, platform colors from config,
  English UI, caption Primary/Alt toggle.
- **Image tool is configurable** (`image_tool` in profile.json) — Google Flow, Midjourney, DALL·E,
  Ideogram, etc. Still no API; prompts are generated for manual use.
- **Optional featured topic**: `brand.featured_topic` + `featured_min_pct` replace the old fixed
  "min 30% of posts" self-promo quota (off by default).
- Added `LICENSE` (MIT) and a **"Make it yours"** customization guide in `README.md`.

### Added
- **Role `scriptwriter`** (7th role): full scene-by-scene `video_script` (shot, on-screen text,
  primary/secondary voiceover, b-roll, duration, SFX, music) for `short-video`/`long-video` posts.
  Pipeline: researcher → planner → copywriter → **scriptwriter** → image-prompt → editor.

### Known limitations
- **DuckDuckGo** (`search.sh ddg`) may be blocked in some sandboxed environments (endpoints return
  `000`); `ddg.sh` degrades safely (valid empty JSON). RSS covers general news reliably.

## [0.1.0] — 2026-07-30

Initial greenfield scaffolding of the multi-agent social-media planner (roles, free-search helpers,
multi-CLI adapters from one prompt source, JSON-schema contract, build-less Vue viewer, `/daily-plan`
command). Superseded by the generalization above.
