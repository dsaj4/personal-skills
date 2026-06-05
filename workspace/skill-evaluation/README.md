# Skill Evaluation

This workspace is the quarantine and review area for skills that should not be active globally or project-locally while they are being reviewed.

Skills stored here keep their normal `SKILL.md` structure, but this workspace is excluded from the active skill inventory. Use the dedicated evaluation scanner from `skill-registry-control` to index this workspace.

## Statuses

- `unreviewed`: Moved into evaluation but not yet assessed.
- `revising`: Confirmed as needing changes.
- `passed`: Reviewed and approved for possible reinstall or restore.
- `retired`: Kept for reference but no longer recommended.
- `backup-only`: Stored as backup only, not part of evaluation.

## Layout

```text
skill-evaluation/
├── registry/
│   ├── evaluation-index-latest.json
│   ├── evaluation-index-latest.md
│   └── global-impact.md
├── candidates/
│   ├── unreviewed/
│   ├── revising/
│   ├── passed/
│   ├── retired/
│   └── backup-only/
├── reports/
└── templates/
```

Each candidate should use:

```text
candidates/<status>/<skill-name>/
├── SKILL.md
├── evaluation-card.md
└── ...
```

## Rules

- Move evaluated skills out of active global/project roots so they cannot trigger.
- Do not leave tombstones in the original active location.
- Keep impact records at the skill level, not as per-action logs.
- Run `scan_evaluation.ps1` after moving, editing, or changing the status of evaluation candidates.
