# Platform Specs

**Platforms and their specs are defined in `config/profile.json` → `platforms`.** This file
explains the fields and gives generic guidance; edit `profile.json` to add, remove, or tune a
platform (no code changes needed).

## Each platform entry
```jsonc
{
  "id": "instagram",              // stable id used in posts (post.platform)
  "label": "Instagram",           // display name
  "color": "#E1306C",             // brand color for the viewer
  "formats": ["image","carousel","short-video"],  // allowed post.format values
  "aspect_ratios": ["4:5","1:1","9:16"],           // valid image/video ratios
  "hashtag_range": [3, 8],        // min/max hashtags
  "post_times": ["11:00","19:00"],// recommended times (planner picks from these)
  "video": true,                  // does this platform do video?
  "requires": ["video_outline"]   // fields the editor/assembly enforce for this platform
}
```

## `requires` values the pipeline understands
- `video_outline` — post must include a non-empty `video_outline`.
- `video_script` — video-format posts must include a full `video_script` (enforced via `format`).
- `youtube` — post must include the `youtube` object (`title`, `description`, `tags`, `thumbnail_prompt`).

## Post times
`post_times` are recommendations only (approximate prime time for your audience). Set them in the
brand's timezone (`profile.json` → `timezone`). The planner picks one per post; the editor accepts
`HH:MM` with an optional trailing label (e.g. `19:00` or `19:00 WIB`).

## Topic allocation (planner guidance)
Spread posts across `niche.topics` (`profile.json`). If `brand.featured_topic` is set with
`brand.featured_min_pct` > 0, give at least that share of slots to the featured topic; otherwise
balance evenly. Avoid two posts with the same angle on the same day.
