---
description: Generate today's social-media schedule + post ideas via the multi-agent team
agent: producer
---
Run the on-demand daily content pipeline: researcher → planner → copywriter → scriptwriter →
image-prompt → editor, then `python3 scripts/assemble.py --date <date>`.

Focus follows `config/profile.json` (brand, niche, platforms, language).
Optional extra focus for today: $ARGUMENTS

Report theme_of_day, post count per platform, and the output path. Remind the user how to open
the viewer (`python3 -m http.server 8080` → `/viewer/`).
