#!/usr/bin/env python3
"""assemble.py — merge draft plan -> plan.json (schema-validated) + plan.md, update index.json.

Flow:
  python3 scripts/assemble.py --date YYYY-MM-DD [--validate-only]

Reads (whichever exist, plan.draft.json takes priority):
  output/<date>/plan.draft.json  -> { theme_of_day?, sources?, posts:[...] }
  output/<date>/research.json    -> fallback for sources when the draft has none

Writes:
  output/<date>/plan.json
  output/<date>/plan.md
  output/index.json  (list of dates + summary)

All niche settings (platforms, per-platform rules, timezone, language, image tool) come from
config/profile.json — see that file to customize. Uses stdlib + (optional) jsonschema.
"""
import argparse, json, os, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTDIR = os.path.join(ROOT, "output")
SCHEMA_PATH = os.path.join(ROOT, "config", "schema", "daily-plan.schema.json")
PROFILE_PATH = os.path.join(ROOT, "config", "profile.json")

REQUIRED_POST = ["id", "platform", "topic", "format", "idea", "caption_primary",
                 "hashtags", "recommended_post_time", "source_refs", "status"]


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_profile():
    return load_json(PROFILE_PATH, {}) or {}


PROFILE = load_profile()
PLATFORMS = {p.get("id") for p in PROFILE.get("platforms", []) if p.get("id")}
# platform id -> list of required fields (e.g. ["video_outline", "youtube", "video_script"])
PLATFORM_REQUIRES = {p["id"]: p.get("requires", [])
                     for p in PROFILE.get("platforms", []) if p.get("id")}
TZ_OFFSET_HOURS = (PROFILE.get("timezone", {}) or {}).get("utc_offset_hours", 0)
IMAGE_TOOL = PROFILE.get("image_tool", {}) or {}


def language_policy():
    lang = PROFILE.get("language", {}) or {}
    prim = lang.get("caption_primary", "en")
    sec = lang.get("caption_secondary")
    img = lang.get("image_prompt_language", "en")
    parts = [f"caption primary: {prim}"]
    if sec:
        parts.append(f"secondary: {sec}")
    parts.append(f"image prompt: {img}")
    return "; ".join(parts)


def now_local_iso():
    # profile timezone offset, no external zoneinfo dependency
    tz = datetime.timezone(datetime.timedelta(hours=TZ_OFFSET_HOURS))
    return datetime.datetime.now(tz).replace(microsecond=0).isoformat()


def profile_validate(plan):
    """Config-driven checks the JSON schema can't express (platform set, per-platform
    required fields, video format). Always runs, whether or not jsonschema is installed."""
    errs = []
    for i, p in enumerate(plan.get("posts", [])):
        pid = p.get("id", f"#{i}")
        plat = p.get("platform")
        if PLATFORMS and plat not in PLATFORMS:
            errs.append(f"post {pid}: platform '{plat}' not in config/profile.json platforms")
        # per-platform required fields, driven by profile 'requires'
        for req in PLATFORM_REQUIRES.get(plat, []):
            if req == "video_script":
                continue  # handled by the format check below
            if not p.get(req):
                errs.append(f"post {pid}: platform '{plat}' requires '{req}'")
        if p.get("format") in ("short-video", "long-video"):
            vs = p.get("video_script")
            if not isinstance(vs, dict) or not vs.get("scenes"):
                errs.append(f"post {pid}: video format needs video_script.scenes")
    return errs


def manual_validate(plan):
    """Lightweight structural fallback used when jsonschema isn't installed."""
    errs = []
    for key in ("date", "posts"):
        if key not in plan:
            errs.append(f"missing top-level '{key}'")
    for i, p in enumerate(plan.get("posts", [])):
        pid = p.get("id", f"#{i}")
        for f in REQUIRED_POST:
            if f not in p or p[f] in (None, "", []):
                errs.append(f"post {pid}: missing/empty '{f}'")
        if not isinstance(p.get("source_refs"), list) or not p.get("source_refs"):
            errs.append(f"post {pid}: source_refs must be a non-empty list")
    return errs


def validate(plan):
    errs = list(profile_validate(plan))  # always enforce config-driven rules
    schema = load_json(SCHEMA_PATH)
    try:
        import jsonschema  # type: ignore
        if schema:
            jsonschema.validate(plan, schema)
    except ImportError:
        errs += manual_validate(plan)
    except Exception as e:  # jsonschema.ValidationError
        errs.append(str(e).split("\n")[0])
    return errs


def render_md(plan):
    L = []
    L.append(f"# Content Plan — {plan.get('date','')}")
    L.append("")
    L.append(f"**Theme:** {plan.get('theme_of_day','-')}  ")
    L.append(f"**Timezone:** {plan.get('timezone','')}  ")
    L.append(f"**Generated:** {plan.get('generated_at','')}  ")
    L.append(f"**Language policy:** {plan.get('language_policy','')}")
    L.append("")
    posts = plan.get("posts", [])
    # per-platform summary
    by_plat = {}
    for p in posts:
        by_plat.setdefault(p.get("platform", "?"), 0)
        by_plat[p["platform"]] += 1
    L.append("## Summary")
    L.append(" · ".join(f"**{k}**: {v}" for k, v in by_plat.items()) or "-")
    L.append(f"\nTotal posts: **{len(posts)}**")
    L.append("")
    L.append("## Posts")
    for p in posts:
        L.append("")
        L.append(f"### {p.get('id','')} — {p.get('platform','').upper()} · `{p.get('topic','')}` · {p.get('format','')}")
        L.append(f"- ⏰ **Post time:** {p.get('recommended_post_time','-')} · **Status:** {p.get('status','-')}")
        if p.get("hook"):
            L.append(f"- 🎣 **Hook:** {p['hook']}")
        L.append(f"- 💡 **Idea:** {p.get('idea','')}")
        if p.get("angle"):
            L.append(f"- 🎯 **Angle:** {p['angle']}")
        if p.get("caption_primary"):
            L.append(f"- 📝 **Caption:** {p['caption_primary']}")
        if p.get("caption_secondary"):
            L.append(f"- 📝 **Caption (alt):** {p['caption_secondary']}")
        if p.get("hashtags"):
            L.append(f"- #️⃣ {' '.join(p['hashtags'])}")
        if p.get("call_to_action"):
            L.append(f"- 📣 **CTA:** {p['call_to_action']}")
        if p.get("video_outline"):
            L.append("- 🎬 **Video outline:**")
            for step in p["video_outline"]:
                L.append(f"    - {step}")
        vs = p.get("video_script")
        if vs and vs.get("scenes"):
            dur = vs.get("total_duration", "")
            lang = vs.get("voiceover_lang", "")
            L.append(f"- 🎥 **Video script** ({dur}{' · VO ' + lang if lang else ''}):")
            if vs.get("hook_line"):
                L.append(f"    - **Hook:** {vs['hook_line']}")
            for sc in vs["scenes"]:
                head = sc.get("scene", "")
                L.append(f"    - **Scene {head}**" + (f" ({sc['duration']})" if sc.get("duration") else ""))
                if sc.get("shot"):
                    L.append(f"        - 🎞️ *Shot:* {sc['shot']}")
                if sc.get("on_screen_text"):
                    L.append(f"        - 🔤 *On-screen:* {sc['on_screen_text']}")
                if sc.get("voiceover_primary"):
                    L.append(f"        - 🎙️ *VO:* {sc['voiceover_primary']}")
                if sc.get("voiceover_secondary"):
                    L.append(f"        - 🎙️ *VO (alt):* {sc['voiceover_secondary']}")
                if sc.get("broll"):
                    L.append(f"        - 🎬 *B-roll:* {sc['broll']}")
                if sc.get("sfx"):
                    L.append(f"        - 🔊 *SFX:* {sc['sfx']}")
            if vs.get("cta_line"):
                L.append(f"    - **CTA:** {vs['cta_line']}")
            if vs.get("music"):
                L.append(f"    - 🎵 *Music:* {vs['music']}")
        if p.get("thread_parts"):
            L.append("- 🧵 **Thread:**")
            for part in p["thread_parts"]:
                L.append(f"    - {part}")
        yt = p.get("youtube")
        if yt:
            L.append(f"- ▶️ **YouTube title:** {yt.get('title','')}")
            L.append(f"    - **Desc:** {yt.get('description','')}")
            if yt.get("tags"):
                L.append(f"    - **Tags:** {', '.join(yt['tags'])}")
        ip = p.get("image_prompt")
        if ip:
            tool_name = ip.get("tool") or IMAGE_TOOL.get("name", "your image tool")
            tool_url = IMAGE_TOOL.get("url", "")
            L.append(f"- 🖼️ **Image prompt ({tool_name}, {ip.get('aspect_ratio','')}):**")
            L.append(f"    - `{ip.get('prompt','')}`")
            if ip.get("negative_prompt"):
                L.append(f"    - _neg:_ {ip['negative_prompt']}")
            gen_line = f"    - 👉 Generate manually in {tool_name}"
            if tool_url:
                gen_line += f": {tool_url}"
            L.append(gen_line)
        if p.get("source_refs"):
            L.append("- 🔗 **Sources:** " + ", ".join(p["source_refs"]))
    L.append("")
    return "\n".join(L)


def update_index(plan, date):
    idx_path = os.path.join(OUTDIR, "index.json")
    idx = load_json(idx_path, {"dates": []})
    dates = {d["date"]: d for d in idx.get("dates", [])}
    dates[date] = {
        "date": date,
        "theme_of_day": plan.get("theme_of_day", ""),
        "post_count": len(plan.get("posts", [])),
        "generated_at": plan.get("generated_at", ""),
    }
    idx["dates"] = sorted(dates.values(), key=lambda d: d["date"], reverse=True)
    with open(idx_path, "w", encoding="utf-8") as f:
        json.dump(idx, f, ensure_ascii=False, indent=2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--validate-only", action="store_true")
    args = ap.parse_args()

    ddir = os.path.join(OUTDIR, args.date)
    draft = load_json(os.path.join(ddir, "plan.draft.json"))
    research = load_json(os.path.join(ddir, "research.json"), {})
    if draft is None:
        print(f"ERROR: {ddir}/plan.draft.json not found. Run the pipeline first.", file=sys.stderr)
        sys.exit(2)

    posts = draft.get("posts", [])
    sources = draft.get("sources")
    if not sources and research:
        sources = [{"title": it.get("title"), "url": it.get("url"),
                    "source_type": it.get("source_type"),
                    "why_relevant": it.get("summary", "")}
                   for it in research.get("items", [])
                   if it.get("url") in set(research.get("shortlist", []))][:15]

    plan = {
        "date": args.date,
        "timezone": (PROFILE.get("timezone", {}) or {}).get("iana", "UTC"),
        "generated_at": now_local_iso(),
        "theme_of_day": draft.get("theme_of_day", ""),
        "language_policy": language_policy(),
        "sources": sources or [],
        "posts": posts,
    }

    errs = validate(plan)
    if errs:
        print("VALIDATION FAILED:", file=sys.stderr)
        for e in errs:
            print("  - " + e, file=sys.stderr)
        sys.exit(1)
    print("Schema OK ✓")

    if args.validate_only:
        return

    with open(os.path.join(ddir, "plan.json"), "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=2)
    with open(os.path.join(ddir, "plan.md"), "w", encoding="utf-8") as f:
        f.write(render_md(plan))
    update_index(plan, args.date)
    print(f"Wrote {ddir}/plan.json + plan.md")
    print(f"Updated {OUTDIR}/index.json")


if __name__ == "__main__":
    main()
