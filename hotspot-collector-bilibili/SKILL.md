---
name: hotspot-collector-bilibili
description: Manage Hotspot Collector Bilibili workflows in E:\Project\hotspot-collector. Use for Bilibili subscriptions, user dynamics, video lists, followings, Bilibili hotspots, Bilibili subtitle collection, BILIBILI_COOKIE status, BVID extraction, or Bilibili adapter changes.
---

# Hotspot Collector Bilibili

Use this skill for all Bilibili-related work in `E:\Project\hotspot-collector`.

## Commands

```text
npm.cmd run collect:subscriptions
npm.cmd run discover:bilibili-followings
npm.cmd run collect:subscriptions:followings
npm.cmd run collect:hotspots
npm.cmd run collect:bilibili-subtitles
npm.cmd run collect:bilibili-subtitles -- --max-items=10
npm.cmd run source:detect -- https://space.bilibili.com/289842886
npm.cmd run secrets:status
npm.cmd run browser:status -- --platform=bilibili
npm.cmd run check
```

## Code Anchors

| Need | Start here |
|---|---|
| Subscription coordinator | `src/collectors/subscriptions.ts` |
| Bilibili subscription adapter | `src/adapters/subscriptions/bilibili.ts` |
| Bilibili hotspot adapter | `src/adapters/hotspots/bilibili.ts` |
| Subtitle collector | `src/collectors/bilibili-subtitles.ts` |
| Subtitle adapter | `src/adapters/subscriptions/bilibili-subtitles.ts` |
| Browser session commands | `src/core/browser-session.ts` |
| Secret status/storage | `src/core/secrets.ts` |
| Source detection/templates | `src/sources/detect.ts` |
| Types | `src/types.ts` |

## Subtitle Rule

Only collect existing platform subtitles with `yt-dlp`. Do not download audio and do not run ASR/Whisper. If a video has no available subtitle, return `empty` or `unavailable` health and leave transcript output empty.

## Data Flow

```text
Bilibili subscription/hotspot item
  -> extract video URL/BVID
  -> collect:bilibili-subtitles
  -> yt-dlp subtitle-only fetch
  -> data/raw/<date>/*.json
  -> data/normalized/<date>/video-transcripts.jsonl
  -> data/health/source-health.json
```

## Boundaries

- `BILIBILI_COOKIE` is opt-in and must be explicitly approved.
- Do not print full cookies or tokens.
- Do not bypass login walls or anti-bot controls.
- Anonymous endpoints may return empty/error health; do not fake successful items.
