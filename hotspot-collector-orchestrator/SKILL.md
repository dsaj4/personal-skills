---
name: hotspot-collector-orchestrator
description: Route and operate the Hotspot Collector project at E:\Project\hotspot-collector. Use when the user asks to run the main collection pipeline, collect today's sources, decide which hotspot/subscription/Bilibili/WeChat/feed workflow to use, inspect source health, or coordinate multiple Hotspot Collector tasks.
---

# Hotspot Collector Orchestrator

Use this as the project-level router for `E:\Project\hotspot-collector`.

## First Moves

1. Work from `E:\Project\hotspot-collector`.
2. Read `AGENTS.md` before implementation work.
3. Prefer existing npm commands over ad hoc scripts.
4. Treat normalized JSON/JSONL as the internal source of truth; RSS/XML is compatibility output.

## Route Requests

| User intent | Use this workflow |
|---|---|
| Run the whole current pipeline | `npm.cmd run collect:all` |
| Collect public hotspot lists | `hotspot-collector-hotspots` |
| Manage Bilibili subscriptions, followings, or subtitles | `hotspot-collector-bilibili` |
| Collect WeChat public-account feeds | `hotspot-collector-wechat` |
| Generate RSS/JSON Feed output or inspect report-stage commands | `hotspot-collector-feeds-reports` |
| Validate, schedule, inspect health, or maintain the project | `hotspot-collector-maintenance` |

## Main Commands

```text
npm.cmd run collect:all
npm.cmd run schedule:plan
npm.cmd run schedule:run -- --max-tasks=1
npm.cmd run feed:generate
npm.cmd run check
```

`collect:all` runs subscriptions, hotspots, and the Bilibili subtitle enrichment step. It does not run ASR transcription.

## Outputs To Inspect

```text
data/raw/<date>/*.json
data/normalized/<date>/subscriptions.jsonl
data/normalized/<date>/hotspots.jsonl
data/normalized/<date>/video-transcripts.jsonl
data/health/source-health.json
data/scheduler/state.json
reports/feeds/
```

## Boundaries

- Do not bypass login walls, anti-bot controls, paywalls, or platform restrictions.
- Cookie-based paths require explicit user approval and must not be enabled by default.
- Treat platform heat as a signal, not verified fact.
- Keep report/material generation design-stage unless the user explicitly asks to work there.
