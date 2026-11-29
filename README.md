# Desi Cinematic Storytelling

<div align="center">

**An original, rights-conscious workflow for planning and producing short cinematic films.**

[![Version](https://img.shields.io/badge/version-1.0-blue.svg)](#)
[![License](https://img.shields.io/badge/license-independent-success.svg)](#)
[![Platform](https://img.shields.io/badge/platform-Claude%20%2B%20Higgsfield-purple.svg)](#)

Plan every beat. Lock every character and location. Generate only what has been approved.

</div>

---

## What it does

This Claude skill acts as a director, writer, cinematographer, continuity supervisor, generation operator, and editor for original short-form cinema.

| Mode | Purpose |
|---|---|
| `PLAN` | Create the story, bible, shot list, prompts, budget, and edit plan without spending credits |
| `PRODUCE` | Generate approved references and shots through the connected Higgsfield tools |
| `CONTINUE` | Resume a project and complete only missing shots using an existing manifest |
| `AUDIT` | Review supplied footage or timelines without generating new media |

It supports Indian stories and localized variants, superhero parodies, serialized reels, trailers, commercials, and 9:16 or 16:9 deliverables.

---

## Production workflow

```text
Brief ──> Story ──> Character & Location Bible ──> Shot Plan
                                  │
                                  v
                         Approved References
                                  │
                                  v
                         Test Shot ──> Batch Generation
                                  │
                                  v
                         Edit, QC & Delivery
```

The skill keeps an exact production contract, chronological continuity ledger, generation log, and editor handoff for every project.

---

## Install

### Claude

1. Enable **Code execution / Skills** if they are available for your account.
2. Open **Customize > Skills**.
3. Upload a ZIP containing the single `desi-cinematic-storytelling/` root folder.
4. Enable the skill.
5. Connect and authorize **Higgsfield** separately.
6. Start a new chat and ask Claude to use `desi-cinematic-storytelling`.

### Claude Code

Place this skill directory in the skills location supported by your Claude Code installation, then start a session in that environment.

> No API key is embedded in this repository. Live model availability, MCP tools, credit prices, and approval flows are discovered from the active environment.

---

## Try it

```text
Use desi-cinematic-storytelling to create an original 45-second Indian corporate superhero short,
9:16, no dialogue.

First give the story, character bible, shot prompts, budget, and edit plan.
Do not spend credits until I approve.

Then use Higgsfield to generate the approved references and pilot shot.
```

Replace the genre, locale, duration, aspect ratio, dialogue, or audio preferences for another project.
To continue existing work, provide the project manifest and the real asset IDs.

<details>
<summary><strong>More example requests</strong></summary>

- Plan a 30-second rural comedy with no dialogue and zero paid generation calls.
- Resume a 60-second film using existing approved character IDs and complete only missing shots.
- Audit a supplied timeline and produce a continuity and edit-quality report.
- Build an original reel using film grammar without recreating or cloning another creator's work.

</details>

---

## Repository guide

| Path | Purpose |
|---|---|
| [`SKILL.md`](SKILL.md) | Main skill instructions and production process |
| [`templates/project-manifest.json`](templates/project-manifest.json) | Machine-readable project contract |
| [`templates/production-plan.md`](templates/production-plan.md) | Human-readable production plan |
| [`references/visual-language.md`](references/visual-language.md) | Visual grammar and continuity conventions |
| [`references/prompt-recipes.md`](references/prompt-recipes.md) | Reusable still and motion prompt patterns |
| [`references/higgsfield-workflow.md`](references/higgsfield-workflow.md) | Live connector and generation workflow |
| [`references/edit-and-quality.md`](references/edit-and-quality.md) | Editing, export, and QC checklist |
| [`references/source-study.md`](references/source-study.md) | Generalized visual observations |
| [`examples/corporate-hero.md`](examples/corporate-hero.md) | Worked 45-second example |

---

## Before production

- Character identities, location layout, props, wardrobe, and reference rights are locked before animation.
- The skill uses original or authorized content only.
- It requests approval before paid generation unless an explicit scoped budget and native confirmation already apply.
- Real job IDs, output IDs, estimated and actual costs, status, and QC notes are tracked.
- If a connector or editing tool is unavailable, the skill provides copy-ready prompts and marks outputs as `NOT GENERATED`.

---

## Important limitations

This is an **independent educational skill**.

Source footage is not distributed, and the repository does not contain a source audio analysis, manually verified cut list, or a completed live Claude/Higgsfield production test. The skill provides generalized observations and deliberately avoids presenting them as authenticated production methods.

> Model quality, identity consistency, asset availability, costs, and native approvals may vary. The skill never promises virality or an exact replica of another filmmaker's work.

---

## Documentation

- [Using Claude skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Creating custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)
- [Claude Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
