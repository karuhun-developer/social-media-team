---
name: video-script
description: Write a full scene-by-scene video script (shot, on-screen text, primary/secondary voiceover, b-roll, duration) for video-format posts. Use after the caption is done.
---
# Skill: Video Script

Turn a short `video_outline` into a production-ready `video_script` (scene-by-scene) for video posts.
Read `config/profile.json` first — caption/voiceover language comes from its `language` block.

## When to use
Post `format` = `short-video` or `long-video` (e.g. TikTok, YouTube Shorts/long, Instagram Reels).
Non-video formats → `null`.

## `video_script` structure
```json
{
  "total_duration": "30s",
  "voiceover_lang": "primary | secondary | mix",
  "hook_line": "voiceover for the first 3 seconds",
  "scenes": [
    { "scene": "1 (0-3s)", "duration": "3s", "shot": "close-up of the subject",
      "on_screen_text": "SHORT punchy line", "voiceover_primary": "...", "voiceover_secondary": "...",
      "broll": "supporting footage", "sfx": "whoosh" }
  ],
  "cta_line": "closing call to action",
  "music": "mood / genre"
}
```

- `voiceover_primary` = `language.caption_primary`. `voiceover_secondary` = `language.caption_secondary`
  (omit if `caption_secondary` is null).

## Duration guidance
- Short-form (TikTok / Reels / Shorts): keep it tight, typically 15–60s.
- Long-form (YouTube long): `total_duration` = sum of chapter durations.
- Follow the per-platform hints in `config/profile.json`.

## Tips
- Keep on-screen text short. Match the tone to the brand voice in `prompts/shared/style-guide.md`.
- Stay consistent with the `hook` / `angle` / `caption` from the copywriter — don't invent a new story.
- Align with the post's `image_prompt` / thumbnail.
