---
name: hotspot-collector-feeds-reports
description: Generate and inspect Hotspot Collector feed/report outputs. Use for feed:generate, RSS output, JSON Feed output, reports/feeds, report:daily, material-card commands, or explaining output-stage boundaries in E:\Project\hotspot-collector.
---

# Hotspot Collector Feeds Reports

Use this skill for output-stage work in `E:\Project\hotspot-collector`.

## Commands

```text
npm.cmd run feed:generate
npm.cmd run feed:generate -- --kind=subscriptions
npm.cmd run feed:generate -- --kind=hotspots
npm.cmd run report:daily
npm.cmd run check
```

Experimental/design-stage commands:

```text
npm.cmd run materials:generate
npm.cmd run sync:content-system
```

## Code Anchors

| Need | Start here |
|---|---|
| Feed generation coordinator | `src/feeds/generate.ts` |
| RSS/JSON Feed formatting | `src/feeds/format.ts` |
| Daily report command | `src/reports/daily.ts` |
| Report placeholder writer | `src/core/storage.ts` |
| Material card design-stage code | `src/materials/` |
| Output types | `src/types.ts` |

## Output Flow

```text
data/normalized/<date>/subscriptions.jsonl
data/normalized/<date>/hotspots.jsonl
  -> feed:generate
  -> reports/feeds/subscriptions.rss
  -> reports/feeds/subscriptions.json
  -> reports/feeds/hotspots.rss
  -> reports/feeds/hotspots.json
```

## Boundaries

- `feed:generate` reads existing normalized JSONL; it does not refetch platforms.
- `report:daily` currently returns an explicit `not implemented` placeholder.
- Do not present material-card or content-system sync as production-ready unless the code and docs are updated.
