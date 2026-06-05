---
name: bili-ai-crawl-monitor
description: Monitor and operate the local Bilibili time-range crawl watchdog for keyword-based runs, especially the `ai` crawl in `D:\Pyproject\Chronos-Vox`. Use this skill whenever the user asks to start, stop, inspect, recover, or continue the MediaCrawler Bilibili time-range crawl; mentions “监控爬虫”, “检查抓取状态”, “恢复爬取”, “断点续传”, “ai 爬取”, “B站时间范围抓取”; or wants the agent to babysit crawl health and restart after failures.
---

# Bili AI Crawl Monitor

## Overview

Use this skill to run and supervise the local Bilibili time-range crawl watchdog that lives in the `Chronos-Vox` workspace. The watchdog already knows how to:

- start a Bilibili time-range crawl for keyword `ai`
- enforce the current crawl limits
- persist checkpoint state by `keyword/day/page`
- keep one child process and one browser session alive while it crawls backward day by day
- restart after abnormal child exits
- continue from the time checkpoint instead of restarting the whole range

This skill is for operations and recovery. Prefer it over ad-hoc commands whenever the user wants the crawl watched or repaired.

## Primary files

- Launcher: `D:\Pyproject\Chronos-Vox\scripts\start_bili_ai_monitor.ps1`
- Monitor core: `D:\Pyproject\Chronos-Vox\scripts\bili_ai_time_range_monitor.py`
- Single-run runner: `D:\Pyproject\Chronos-Vox\scripts\run_bili_ai_time_range_job.py`
- Monitor status: `D:\Pyproject\Chronos-Vox\artifacts\ai_crawl_monitor\status.json`
- Time checkpoint: `D:\Pyproject\Chronos-Vox\artifacts\ai_crawl_monitor\checkpoint.json`
- Monitor log: `D:\Pyproject\Chronos-Vox\artifacts\ai_crawl_monitor\monitor.log`
- Crawler log: `D:\Pyproject\Chronos-Vox\artifacts\ai_crawl_monitor\crawler.log`
- Crawl data: `D:\Pyproject\Chronos-Vox\artifacts\ai_crawl_data`

## Default operating model

1. Read `status.json` first if it exists.
2. Read `checkpoint.json` when the user asks about progress, resume position, or abnormal exits.
3. Use the PowerShell launcher for normal operations.
4. Trust the watchdog to restart abnormal child exits automatically.
5. By default, the watchdog runs in continuous backward backfill mode: it starts from the configured `StartDay`, finishes one day, then automatically moves to the previous day without replacing the child process.
6. If the watchdog is repeatedly restarting, inspect `monitor.log` and `crawler.log` and summarize the failure pattern.
7. If needed, stop and restart the watchdog with the same command so it resumes from checkpoint.

## Commands

Run all commands from any directory; the launcher resolves the workspace root itself.

### Start the watchdog

```powershell
powershell -ExecutionPolicy Bypass -File D:\Pyproject\Chronos-Vox\scripts\start_bili_ai_monitor.ps1 -Action start
```

### Start with an explicit starting day and older bound

```powershell
powershell -ExecutionPolicy Bypass -File D:\Pyproject\Chronos-Vox\scripts\start_bili_ai_monitor.ps1 -Action start -Keyword ai -StartDay 2026-03-17 -OldestDay 2026-03-01
```

### Check status

```powershell
powershell -ExecutionPolicy Bypass -File D:\Pyproject\Chronos-Vox\scripts\start_bili_ai_monitor.ps1 -Action status
```

### Stop the watchdog

```powershell
powershell -ExecutionPolicy Bypass -File D:\Pyproject\Chronos-Vox\scripts\start_bili_ai_monitor.ps1 -Action stop
```

## How to interpret status

Read these fields from `status.json`:

- `monitor_state`: `running`, `restarting`, `stopping`, `stopped`, `completed`, or `error`
- `healthy`: quick health signal
- `child_pid`: active crawl child process
- `restart_count`: how many times the watchdog has relaunched the child
- `last_repair_action`: whether it simply restarted or changed strategy
- `continuous_backfill`: whether the watchdog is doing single-process backward backfill
- `oldest_day`: how far backward it will continue
- `checkpoint`: embedded snapshot of the time resume state

Read these fields from `checkpoint.json`:

- `current_day`: the day currently being crawled
- `resume_day`: the day that will be resumed next
- `resume_page`: the page that will be resumed next
- `notes_count_this_day`: how many accepted videos are already counted for that day
- `total_notes_crawled_for_keyword`: total accepted videos so far for the keyword
- `reason`: why the checkpoint was last updated

## Recovery workflow

When the user asks “看看有没有异常” or similar:

1. Read `status.json`.
2. If `monitor_state` is `running` and `healthy` is `true`, summarize:
   - current time range
   - current checkpoint day/page
   - restart count
   - last output time
3. If `monitor_state` is `restarting`, mention that auto-recovery is already in progress and report the latest `last_repair_action`.
4. If `monitor_state` is `error`, `stopped`, or `completed` unexpectedly:
   - read `monitor.log` tail
   - read `crawler.log` tail
   - report the most likely cause
   - restart with the same command if the user wants continued monitoring

## Important behavior

- Time resume is page-based, not only title-based. The checkpoint persists `day/page`.
- Continuous mode is single-process. When a day completes, the same child process immediately switches to the previous day.
- If the child crashes mid-page, the resume point is the most recent completed page. This may replay part of the current page, and title dedupe prevents duplicate accepted content.
- The watchdog already auto-restarts abnormal child exits. Do not overreact to a single restart; inspect `restart_count` and log patterns.
- The current default monitor is designed around Bilibili time-range crawl for keyword `ai`.

## Reporting format

When the user asks for status, prefer a short operational summary:

```markdown
当前状态：running
时间范围：2026-03-01 -> 2026-03-17
断点位置：2026-03-12 第 3 页
今日已收：12
累计已收：87
自动重启次数：1
最近异常：无
```

When there is a failure, include:

- whether the watchdog is still alive
- whether the child is alive
- the checkpoint location
- the most likely cause from the logs
- whether a restart is already in progress or is still needed

## When to inspect logs

Read the tail of `monitor.log` and `crawler.log` when:

- `healthy` is `false`
- `monitor_state` is `error`
- `restart_count` keeps increasing
- the user says the crawl seems stuck
- `last_output_at` is too old relative to the configured check interval

## Boundaries

- This skill is for the local `Chronos-Vox` watchdog, not arbitrary crawlers.
- Prefer using the launcher and status artifacts instead of manually editing checkpoint files.
- Only patch the crawler or monitor code if the user explicitly asks to change behavior.
