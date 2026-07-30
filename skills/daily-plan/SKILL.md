---
name: daily-plan
description: Run the end-to-end daily content pipeline and assemble the output. Use to generate today's schedule + post ideas and merge them into plan.json/plan.md.
---
# Skill: Daily Plan

Orchestrate the daily content pipeline + final assembly. All niche settings come from
`config/profile.json`.

## Pipeline
1. **researcher** → `output/<date>/research.json` (uses the `free-search` skill).
2. **planner** → `posts` skeleton (theme + platform allocation, optional featured topic) → `plan.draft.json`.
3. **copywriter** → caption(s), hook, hashtags, outline.
4. **scriptwriter** → `video_script` for video-format posts.
5. **image-prompt** → the `image_prompt` object (uses the `image-prompt-flow` skill).
6. **editor** → validate → `status: approved`.
7. **assembly**:
   ```bash
   python3 scripts/assemble.py --date <YYYY-MM-DD>            # write plan.json + plan.md + index.json
   python3 scripts/assemble.py --date <YYYY-MM-DD> --validate-only   # schema/config check only
   ```

## Output
`output/<date>/plan.json` (+ `plan.md`), `output/index.json`. Schema: `config/schema/daily-plan.schema.json`.

## Review
```bash
python3 -m http.server 8080   # from the project root
# open http://localhost:8080/viewer/
```
