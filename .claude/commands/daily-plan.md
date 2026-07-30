---
description: Generate today's social-media schedule + post ideas via the multi-agent team.
---
Run the on-demand daily content pipeline.

Call the **producer** agent (`prompts/roles/producer.md`) to orchestrate:
researcher → planner → copywriter → scriptwriter → image-prompt → editor → `assemble.py`.

Everything niche-specific (brand, niche, platforms, language, image tool) comes from
`config/profile.json`. Optional extra focus for today: $ARGUMENTS

At the end, report theme_of_day, post count per platform, and the path to `output/<date>/plan.json`.
Remind the user how to open the viewer: `python3 -m http.server 8080` then `/viewer/`.
