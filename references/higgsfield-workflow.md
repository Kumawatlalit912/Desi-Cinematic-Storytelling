# Higgsfield production protocol

## Setup
Connect Higgsfield to Claude via its connector UI and authorize. In Claude Code use the supported connector setup for that environment. Confirm availability and live tool descriptions before execution. Never put credentials in a skill or ask the user to paste tokens. Ask for Higgsfield's upload window for local assets when remote MCP cannot access chat files; record actual returned IDs. Prefer existing approved asset IDs or character Elements when supported. Do not send unlicensed source videos as motion references.

## Tool-agnostic operation map
Discover tools for: model/options discovery -> asset upload or search -> image generation -> character/Element creation if supported -> cost preview -> video generation -> job status/result -> asset retrieval -> editing/export (only if available). Use actual schemas. REST API examples are NOT MCP schemas. If an operation is unavailable, document the fallback instead of inventing it.
As of 2026-11-29, official Higgsfield documentation describes Seedance 2.5 multimodal references and 4–30 second MCP generations (mode and capabilities vary). Use 4–8s short prototypes at supported draft resolution, often 720p, then final quality after approval. For 0.5s editorial cuts generate supported minimum and trim. Do not exceed current limits; confirm aspect ratio, media roles, model, resolution, audio and credit estimate from tools. A longer model clip is not inherently more coherent.
For stills choose supported Nano Banana Pro, GPT Image or other image model appropriate to references; use Soul Character or Elements when available for recurring identity. For motion fallback consider supported Kling/Cinema Studio only when appropriate and approved. No silent model substitution.

## Production stages and gates
A. Plan (zero generation calls): brief, story, scene and shot list, estimated generation counts, reference list and spending limits.
B. Reference lock: generate hero face/body views, costume and locations as separate assets; select actual canonical IDs; retain rejects separately. Check consistency.
C. Pilot: choose a face and movement shot. Render one approved test. Confirm appearance, motion, continuity and cost.
D. Shot batches: establish shot start keyframe using locked assets; use end frame for targeted motion where supported; include previous shot frame only when continuous. Store job and asset IDs with reference roles. Review actual visuals if accessible.
E. Fix: change one variable at a time; do not replace canonical face to fix motion. Use shorter or simpler movement, a stronger keyframe, better composition or cutaway. Track retries and approvals.
F. Deliver: final selected clips, edit instructions and actual final file only if assembled. Record missing/unreviewed shots.

## Budget and failure
Use live price preview if supported. If absent, describe estimated credits as unknown until confirmation. Explicitly distinguish trial, credits and web-only unlimited access. Don't assume free or unlimited. Never purchase or change subscription. Respect native approvals and user cap; pause further spending when limit is hit. A provider may charge for completed but unusable creative results. If jobs fail, inspect returned error; retry only when justified and authorized. Do not say a queued job is rendered. 
## Sources checked 2026-11-29
- https://higgsfield.ai/blog/Generate-AI-Videos-From-Claude-with-Higgsfield-MCP
- https://higgsfield.ai/creator-hub/help-center/integrations/how-do-i-connect-higgsfield-to-ai-agent
- https://higgsfield.ai/enterprise-help-center/platform/ai-models
- https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides
- https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-seedance
- https://open.higgsfield.ai/models/bytedance/seedance-2.5/reference-to-video/api-reference
