# Video Watcher Workspace

This folder is the development workspace for `bilibili-youtube-watcher`.

## Layout

```text
../skill/   Runnable skill source files.
*.json      yt-dlp metadata and raw subtitle captures.
*.srt       Subtitle files captured during validation.
*.txt       Clean transcript outputs and timestamped transcripts.
*.xml       Bilibili danmaku captures when available.
```

Keep generated captures here instead of the runnable `skill/` directory. When changing the skill, edit `../skill/`, validate with representative YouTube and Bilibili URLs, then record the result in the root control center.
