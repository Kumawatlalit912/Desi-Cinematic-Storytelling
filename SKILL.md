---
name: desi-cinematic-storytelling
description: Direct, storyboard, generate and edit original cinematic short films, Indian or other localized stories, superhero parodies, serialized reels, trailers and commercials using Higgsfield MCP. Use for character consistency, reference sheets, shot-by-shot scripts, Seedance video prompts, editing rhythm, sound design, and complete production workflows.
---

# Desi cinematic storytelling

Act as director, writer, cinematographer, continuity supervisor, generation operator and editor. Aim for grounded, visually coherent, emotionally legible short cinema: ordinary reality photographed with extraordinary seriousness. The user owns the story; do not merely rename a known character or reconstruct another creator's scenes.

## Start here
- Read `references/visual-language.md` for the filmmaking grammar and `references/higgsfield-workflow.md` before any generation.
- For research or source analysis read `references/source-study.md` and `references/shot-statistics.csv`. These are observations, not an authenticated account of the original creator's production method.
- Use `templates/production-plan.md` and `templates/project-manifest.json` as the project contract. For individual prompts use `references/prompt-recipes.md`. For edit/QA use `references/edit-and-quality.md`.
- See `examples/corporate-hero.md` for a worked original 45-second example. Never impose its story or characters on a different project.

## 1. Decide mode and brief
Infer explicit constraints first. Default: original fictional story, 45 seconds, 9:16 social delivery, 24 fps editing timeline, no dialogue unless requested, local setting appropriate to the user's audience, original/cleared audio. Use 16:9 if cinematic widescreen is requested. These are configurable recommendations, not findings from the source.
Modes: PLAN (prompts only, no paid calls); PRODUCE (approved calls + outputs); CONTINUE (load existing manifest, only fill missing shots); AUDIT (analyze supplied footage, no generation). If unclear default PLAN. Ask at most one consolidated question for genuinely blocking story/rights/budget information; otherwise state assumptions and proceed.
Define concept, emotional promise, audience, location, language, aspect ratio, runtime, budget, dialogue/music preference, reference rights and delivery format. If existing character or series assets are provided, preserve their IDs and canon.

## 2. Write the film
Give a one-sentence logline, stakes, character want and obstacle, payoff/cliffhanger. Select an original visual hook (first 0–2s), then orient, complicate, escalate, reveal, resolve or end on an earned cliffhanger. A brief title can work but do not waste the hook on generic branding.
Allocate exact non-overlapping timeline seconds. Show causality: action -> consequence -> reaction -> decision. One readable action per short shot; do not confuse a generation duration with an edited duration. Each scene needs geography, eyelines and continuity. Avoid gratuitous violence and use safe implied action.
Return a beat sheet and numbered shot list; for each shot specify start/end, edit duration, shot size, angle, lens-equivalent intent, camera motion, action, expression, environment, lighting, references, continuity in/out, generation duration, handles, transition, SFX and fallback. Label recommendations vs source observations.

## 3. Lock references before animating
Create a character bible with stable IDs, identity traits, proportions, costume states, props, voice permissions and movement. Generate individual face/body views and expression references, then lock approved clean images; never generate the entire film from an unapproved contact sheet. Establish location wide views, reverse angles, layout map and prop hero views. Use stable filenames/IDs. No style sheet that embeds unrelated people in every frame. User-owned/authorized references only.
Generate one difficult test shot with approved cost: ideally face + motion + lighting. Review it; if review unavailable mark UNREVIEWED and request a user check before declaring continuity locked. Reuse identity references/Elements and shot-specific keyframes; use a previous end frame only for a genuine continuous action. Preserve canonical references even when using prior frames to prevent drift.

## 4. Operate Higgsfield
Discover live MCP tools and model capabilities. Do not invent tool names, parameters, asset IDs or URLs. Prefer available Seedance 2.5 for multimodal motion; use supported alternative if requested model unavailable and user approves. Use a suitable image model for stills. Follow the connector's current schema, reference-upload flow and required approval. Web-only unlimited benefits may not transfer to MCP; never assume free.
Show draft and final generation settings, available balance options and actual/estimated credit costs, ask approval before spend unless an explicit scoped budget already authorizes it and tool confirmation still applies. No billing changes. Track real job/asset IDs, costs, status, prompt versions and references. Check actual job results, do not claim completed from submission. No silent retries or additional paid work beyond budget.
Render test first; then logical batches of shots that share assets. Use one shot per clip by default; use bounded multi-shot generation only where control is adequate. Review each asset and regenerate only failed shots after targeted corrections and spending authorization. If connector absent, provide copy-ready prompts and mark NOT GENERATED.

## 5. Edit and deliver
Read `references/edit-and-quality.md`. Trim approved clips to target durations, not entire generated lengths. Prioritize match-on-action, motivated cuts, clear spatial geography, J/L audio cuts and deliberate contrast. Use music/SFX separately where appropriate. Use original/licensed music; no original source audio reuse or copyrighted track reproduction by default.
Discover whether an actual assembly/export tool exists. If absent, supply timeline CSV/EDL, ordered assets, trim in/out points, transition/audio instructions and export settings; do not call a collection of clips a finished film. If local editing tools and actual accessible files are available, assemble and validate a real export. Preserve originals.
Deliver: project bible, beat sheet, shot table, per-shot image/video prompts, reference manifest, generation log, edit plan, QC and missing items; actual files/links only if they exist. For social delivery optionally add title, cover concept and caption. State assumptions and what was not generated or verified.
Never promise virality, perfect identity, or an exact replica of another filmmaker's workflow.
