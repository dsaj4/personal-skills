# Skill Development Control Center

## Role

The controlling agent maintains this workspace as a collection of skill projects. For every skill, keep the runnable skill body separate from development evidence, record the latest status, and enforce the shared standards below before treating work as complete.

## Project Format

Every project must use this layout:

```text
<project-name>/
  skill/
    SKILL.md
    references/
    scripts/
    agents/
    assets/
  workspace/
    README.md
    research/
    evals/
    validation/
```

Only `skill/` is installable runtime material. `workspace/` is for notes, experiments, generated outputs, test captures, and iteration records. Create optional folders only when needed.

## Shared Standards

- Encoding: save text files as UTF-8. Avoid emoji in runnable skill metadata and core instructions because some shells render them as mojibake.
- Skill body: keep `SKILL.md` focused, preferably under 500 lines. Put long references in `skill/references/`.
- Paths: write skill instructions relative to the skill base directory, for example `{baseDir}/scripts/tool.py`.
- Evidence: keep research, eval prompts, generated artifacts, and validation output under `workspace/`.
- Changes: update this control center whenever a skill's status, next action, or validation evidence changes.
- Validation: before marking a skill ready, check frontmatter, required files, script syntax, and at least one representative workflow where practical.

## Status Ledger

| Project | Runtime skill name | Current state | Latest progress | Next action |
|---|---|---|---|---|
| `beginner-code-logic-reader` | `beginner-code-logic-reader` | Structured project | Skill body already separated; corrupted mojibake research notes rewritten as clean summaries under `workspace/research/`. | Add eval cases for repo/module, file/snippet, and change/diff modes. |
| `bilibili-youtube-watcher` | `video-watcher` | Structured project | Skill body moved under `skill/`; transcript captures moved under `workspace/`; encoding-sensitive emoji removed from runnable docs. | Run script syntax check and validate one YouTube plus one Bilibili transcript path when network/cookies are available. |
| `frontend-skills` | `frontend-skill-router` | Structured project | Router skill created; frontend-design, ui-ux-pro-max, and claude-design migrated under `workspace/bundled-skills/`. | Test routing on one implementation request and one UX critique request. |
| `learning-new-domains` | `learning-new-domains` | Draft skill | Project created with runnable skill body, domain-learning playbook reference, workspace README, and comparison research covering learning-path-builder, learning-coach, education-tutor, socratic, and bmad-domain-research. | Forward-test on one unfamiliar technical topic and one industry/domain topic; then refine checkpoints. |

## Review Checklist

Use this checklist before finishing skill work:

- `skill/SKILL.md` exists and has `name` plus `description` frontmatter.
- Runtime files are inside `skill/`; generated or experimental files are inside `workspace/`.
- Markdown and scripts open cleanly as UTF-8.
- Script files compile or pass a lightweight syntax check.
- Workspace README explains what lives in the workspace.
- `CONTROL_CENTER.md` has current progress and next action.
