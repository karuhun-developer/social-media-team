# Style Guide — Content Voice & Rules

All roles MUST follow these rules. All niche/brand/language specifics come from
**`config/profile.json`** — read it first.

## Language
- **Primary caption** (`caption_primary`): written in `language.caption_primary`. Match the brand
  voice implied by `brand.one_liner` and `niche.description` — natural, to the point, relatable to
  the target audience. A few emoji are fine; don't overdo it.
- **Hook** (first 3 seconds): make it land; keep it short.
- **Secondary caption** (`caption_secondary`): ONLY when `language.caption_secondary` is set — a
  concise variant for a second audience, not a stiff translation.
- **Image prompts**: always in `language.image_prompt_language` (image models obey it best).

## Tone
- Honest, no overclaim. Don't claim things that aren't true of the product/source.
- Educational but light. Prioritize value/insight over hard-selling.
- If `brand.featured_topic` is set, promote it as genuinely useful — invite people to try it,
  never oversell.

## Hashtags
- Stay within each platform's `hashtag_range` (`profile.json`). Mix broad niche tags with a few
  specific/community ones. Keep them relevant — no tag stuffing.

## Prohibited
- Don't invent numbers (stats, users, benchmarks) — use real data from `research.json`.
- No misleading clickbait. A catchy hook must match the actual content.
- No source without a URL. Every post has `source_refs` with real URLs.

## Caption length (guideline)
- Feed/image platforms: 2-4 sentences + CTA.
- Short-video platforms: 1-2 sentences + hashtags (the content lives in the video).
- Text/thread platforms: 1-3 sentences, may split into `thread_parts`.
- Long-video platforms: strong title + 3-5 sentence description + tags.

## CTA (examples — adapt to your niche)
- "Save this for later 👇"
- "Try it and tell me what you think in the comments."
- "Follow for more."
