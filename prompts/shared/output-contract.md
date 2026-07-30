# Output Contract — Required JSON Structure

Every role produces data that `scripts/assemble.py` merges into `plan.json`. Formal schema:
`config/schema/daily-plan.schema.json`. Follow the field names below exactly. Niche-specific
values (platforms, topics, language, image tool) come from `config/profile.json`.

## Files the pipeline writes
- `output/<date>/research.json` — written by the **researcher**.
- `output/<date>/plan.draft.json` — accumulated by planner → copywriter → scriptwriter →
  image-prompt → editor (one file updated in stages, or the producer merges).
- `output/<date>/plan.json` + `plan.md` — written by **assemble.py** (final).

## `research.json`
```json
{
  "date": "YYYY-MM-DD",
  "generated_at": "ISO-8601",
  "items": [
    {
      "title": "string",
      "url": "https://... (MUST be real)",
      "source_type": "hackernews | rss | duckduckgo | websearch",
      "topic": "one of profile.json niche.topics (or a sensible label)",
      "summary": "1-2 sentences on why it's post-worthy",
      "meta": { }
    }
  ],
  "shortlist": ["url1", "url2", "... 10-15 best items"]
}
```

## `plan.json` (final)
```json
{
  "date": "YYYY-MM-DD",
  "timezone": "<from profile.json>",
  "generated_at": "ISO-8601",
  "theme_of_day": "string",
  "language_policy": "<derived from profile.json language>",
  "sources": [
    { "title": "string", "url": "https://...", "source_type": "string", "why_relevant": "string" }
  ],
  "posts": [ /* array of Post, see below */ ]
}
```

## `Post` object
```json
{
  "id": "tiktok-01",
  "platform": "<a platform id from profile.json>",
  "topic": "<a topic from profile.json niche.topics>",
  "format": "image | text | carousel | short-video | long-video",
  "idea": "short summary of the post idea",
  "angle": "point of view",
  "hook": "first 3 seconds",
  "caption_primary": "caption in language.caption_primary",
  "caption_secondary": "optional variant in language.caption_secondary (omit if not configured)",
  "hashtags": ["#Example", "#Niche"],
  "call_to_action": "string",
  "recommended_post_time": "19:00",
  "video_outline": ["hook 0-3s", "..."],
  "video_script": null,
  "youtube": null,
  "thread_parts": [],
  "image_prompt": {
    "tool": "<profile.json image_tool.name>",
    "prompt": "descriptive prompt in image_prompt_language: subject + style + lighting + composition + text overlay",
    "aspect_ratio": "9:16 | 16:9 | 1:1 | 4:5",
    "style": "string",
    "negative_prompt": "blurry, watermark, distorted text"
  },
  "source_refs": ["https://..."],
  "status": "draft | approved | needs-revision"
}
```

## `video_script` object (required for video formats)
Filled by the **scriptwriter** for posts with `format` = `short-video` or `long-video`.
```json
{
  "total_duration": "30s",
  "voiceover_lang": "language code (or 'mix')",
  "hook_line": "opening voiceover line",
  "scenes": [
    {
      "scene": "1 (0-3s)",
      "duration": "3s",
      "shot": "shot/visual description (English is fine as a shooting/editing reference)",
      "on_screen_text": "text shown on screen",
      "voiceover_primary": "narration in the primary language",
      "voiceover_secondary": "narration in the secondary language (optional)",
      "broll": "b-roll / footage suggestion",
      "sfx": "sound effect / music (optional)"
    }
  ],
  "cta_line": "closing CTA line",
  "music": "mood/music suggestion (optional)"
}
```

## Per-platform field rules
- `video_outline`: quick summary. Required for video platforms (see platform `requires`). Empty (`[]`) otherwise.
- `video_script`: full script. **Required** for `short-video`/`long-video`, else `null`. Total scene
  duration must be consistent with the platform's expected length.
- `youtube` (object: `title`, `description`, `tags[]`, `thumbnail_prompt`): required when the
  platform's `requires` includes `youtube`, else `null`.
- `thread_parts` (array of strings): optional, for thread-style text platforms.
- `image_prompt`: required for posts that need a visual (all except pure `text` with no image).
  `tool` = `profile.json` image_tool. Prompt in `image_prompt_language`. (No auto-generation — the
  user pastes the prompt into their image tool.)
- `source_refs`: at least 1 real URL from `research.json`.

## Editor validation
- Every post has the required fields for its platform.
- Hashtag count within the platform's `hashtag_range`.
- `recommended_post_time` is `HH:MM` (optional trailing label).
- No duplicate angle/URL.
- `status` = `approved` if it passes, else `needs-revision` + notes.
