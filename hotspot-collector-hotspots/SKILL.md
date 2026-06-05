---
name: hotspot-collector-hotspots
description: Collect, inspect, debug, or extend Hotspot Collector public hotspot sources. Use for Bilibili popular, Weibo, Zhihu, Douyin, Baidu, GitHub Trending, Hacker News, Google News AI, hotspot JSONL output, hotspot source health, or hotspot adapter changes in E:\Project\hotspot-collector.
---

# Hotspot Collector Hotspots

Use this skill for public hotspot collection in `E:\Project\hotspot-collector`.

## Commands

```text
npm.cmd run collect:hotspots
npm.cmd run collect:all
npm.cmd run feed:generate -- --kind=hotspots
npm.cmd run check
```

## Code Anchors

| Need | Start here |
|---|---|
| Hotspot coordinator | `src/collectors/hotspots.ts` |
| Shared hotspot normalization | `src/adapters/hotspots/common.ts` |
| Bilibili popular | `src/adapters/hotspots/bilibili.ts` |
| Weibo hot | `src/adapters/hotspots/weibo.ts` |
| Zhihu hot | `src/adapters/hotspots/zhihu.ts` |
| Douyin hot | `src/adapters/hotspots/douyin.ts` |
| Baidu hot | `src/adapters/hotspots/baidu.ts` |
| GitHub Trending | `src/adapters/hotspots/github.ts` |
| Hacker News | `src/adapters/hotspots/hacker-news.ts` |
| Google News AI | `src/adapters/hotspots/google-news.ts` |
| Output type | `src/types.ts` -> `HotspotItem` |

## Data Flow

```text
platform public endpoint
  -> hotspot adapter
  -> write raw snapshot
  -> normalize HotspotItem
  -> append data/normalized/<date>/hotspots.jsonl
  -> update data/health/source-health.json
```

## Boundaries

- Use public endpoints or already-approved project paths only.
- Do not treat heat/rank as factual verification.
- Do not add analysis, summaries, or reports inside hotspot adapters.
- Keep each adapter responsible for one source.
