---
name: hotspot-collector-maintenance
description: Validate, schedule, and maintain Hotspot Collector. Use for npm check, fixture validation, source health, scheduler plans/runs, secrets status, browser session status, repository readiness, or safe operational checks in E:\Project\hotspot-collector.
---

# Hotspot Collector Maintenance

Use this skill for operational checks and maintenance in `E:\Project\hotspot-collector`.

## Commands

```text
npm.cmd run typecheck
npm.cmd run test
npm.cmd run validate:fixtures
npm.cmd run check
npm.cmd run schedule:plan
npm.cmd run schedule:run
npm.cmd run schedule:run -- --max-tasks=1
npm.cmd run schedule:run -- --task=collect:hotspots
npm.cmd run secrets:status
npm.cmd run browser:status -- --platform=bilibili
```

## Code Anchors

| Need | Start here |
|---|---|
| Scheduler task definitions | `src/scheduler/tasks.ts` |
| Scheduler execution | `src/scheduler/run.ts` |
| Fixture validator | `src/validators/fixtures.ts` |
| Normalized validators | `src/validators/normalized.ts` |
| Health storage | `src/core/storage.ts` |
| Secrets | `src/core/secrets.ts` |
| Browser sessions | `src/core/browser-session.ts` |
| CI | `.github/workflows/ci.yml` |

## State And Outputs

```text
data/health/source-health.json
data/scheduler/state.json
fixtures/
reports/feeds/
```

## Boundaries

- Do not delete or rewrite local runtime data unless explicitly asked.
- Do not commit `data/`, `node_modules/`, local `.env` files, cookies, tokens, or WeWe RSS runtime output.
- Use `npm.cmd run check` before claiming implementation work is complete.
