---
name: image-prompt-flow
description: Write a text image prompt for the image tool configured in profile.json (Google Flow, Midjourney, DALL·E, Ideogram, etc.). No API — the user generates the image manually. Use when a post needs a visual/thumbnail.
---
# Skill: Image Prompt

Produce a text prompt the user copy-pastes into their image tool. There is no API integration —
generation is 100% manual and tool-agnostic.

Read `config/profile.json` first: use `image_tool.name` / `image_tool.url` for the target tool, and
`language.image_prompt_language` for the prompt language (English is recommended — most models follow
it best).

## `image_prompt` object
```json
{
  "tool": "<image_tool.name from profile.json>",
  "prompt": "subject + setting + style + lighting + composition + text overlay (if any)",
  "aspect_ratio": "9:16 | 16:9 | 1:1 | 4:5",
  "style": "e.g. modern, clean, warm, editorial",
  "negative_prompt": "blurry, watermark, distorted text, extra fingers"
}
```

## Aspect ratio
Pick from the target platform's `aspect_ratios` in `config/profile.json`. Common defaults:
- Vertical video / stories: `9:16`
- Landscape / YouTube thumbnail: `16:9`
- Feed image: `1:1` or `4:5`

## Tips for a good prompt
- If the image has text: write it explicitly, e.g. `bold text overlay "..."`, and ask for high
  contrast + legible type.
- Align with the post's angle & caption; keep the style consistent with the brand feel.
