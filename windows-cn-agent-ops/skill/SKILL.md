---
name: windows-cn-agent-ops
description: Diagnose and prevent recurring Windows Chinese-language environment failures for AI agents, including Chinese file paths, non-ASCII filenames, spaces in paths, PowerShell/cmd quoting, command-line encoding, UTF-8/GBK/UTF-16/BOM issues, mojibake, profile or execution-policy interference, and safe command patterns. Use before risky Windows command-line work involving Chinese paths, batch file operations, Python/Node/Git/rg/ffmpeg subprocess calls, or encoding-sensitive reads/writes; use after failures such as path not found, garbled output, command parsing errors, unexpected shell behavior, or when a new environment-specific failure should be captured as a reusable issue case.
---

# Windows CN Agent Ops

Treat Windows Chinese-environment work as a reliability-sensitive command execution problem. Prevent obvious failures first, diagnose observed failures from evidence, then capture new confirmed cases.

## Mode Router

Use the narrowest mode that fits:

| Situation | Mode | First action |
|---|---|---|
| About to run commands on Windows with Chinese paths, non-ASCII filenames, batch file operations, subprocess calls, or encoding-sensitive reads/writes | Preflight | Apply the safe defaults below; load `references/preflight-patterns.md` only when concrete command patterns are needed |
| A command failed, output is garbled, a file appears missing, or shell parsing is suspicious | Rescue | Load `references/rescue-playbook.md`, then load the focused reference for the suspected failure class |
| A new problem was isolated and fixed | Capture | Load `references/case-template.md` and create or update a reusable case |

## Preflight Defaults

Apply these before risky Windows command-line work:

- Prefer PowerShell-native cmdlets for filesystem operations.
- Use `-LiteralPath` for user-provided or discovered paths whenever the cmdlet supports it; verify support because some creation cmdlets, such as Windows PowerShell 5.1 `New-Item`, do not expose `-LiteralPath`.
- Resolve and test paths before destructive, recursive, or bulk operations.
- Pass paths as arguments or structured values, not interpolated shell fragments.
- Do not enumerate paths in PowerShell and pass string-built delete or move commands to `cmd /c`.
- Avoid command chains that hide which step failed.
- Use `rg` for search, but quote patterns and paths deliberately.
- Specify encoding deliberately for Python text IO when encoding matters.
- Use Node `spawn`/`execFile` argument arrays for path-bearing subprocesses when possible.
- If terminal output is garbled but file content may be valid, inspect bytes or decode explicitly before rewriting.

Load `references/preflight-patterns.md` when you need exact command examples.

## Rescue Defaults

When a failure has already happened:

1. Record the exact failing command and error.
2. Confirm the actual shell and working directory.
3. Confirm target paths with `Test-Path -LiteralPath` and `Resolve-Path -LiteralPath`.
4. Create a minimal reproduction that touches one file or one command boundary.
5. Classify the failure as path, quoting, encoding, profile/policy, toolchain, or unknown.
6. Load the focused reference file for that class.
7. Apply the smallest fix and rerun the minimal reproduction.
8. Rerun the original task only after the minimal reproduction succeeds.
9. Capture new confirmed failures.

Use `scripts/collect_case.ps1`, `scripts/inspect_encoding.py`, or `scripts/path_probe.py` when environment facts, encoding probes, or path visibility checks would make the diagnosis more reliable.

## Reference Loading

- Load `references/preflight-patterns.md` before risky command construction.
- Load `references/rescue-playbook.md` after command, path, shell, or encoding failures.
- Load `references/known-issues.md` when symptoms match a repeated issue.
- Load `references/encoding-notes.md` for mojibake, BOM, UnicodeDecodeError, wrong output encoding, or cross-language text IO.
- Load `references/path-handling.md` for path existence disagreement, Chinese paths, spaces, wildcard characters, long paths, quoting, or relative/absolute confusion.
- Load `references/toolchain-patterns.md` for Python, Node, Git, rg, ffmpeg, npm, pnpm, PowerShell, or cmd-specific boundaries.
- Load `references/case-template.md` when recording a new case.

## Safety Rules

- Never run recursive delete or move on a computed path until the resolved absolute target is verified.
- Prefer native PowerShell cmdlets over shell-string composition for file operations.
- Treat terminal text as unreliable when encoding is suspect; inspect bytes or explicit decodes.
- Do not rewrite files to "fix encoding" until original bytes are backed up or the user requested conversion.
- Distinguish noisy PowerShell profile or execution-policy messages from the actual command result.
- Keep new case records factual: symptoms, reproduction, cause, stable fix, failed commands, working commands.
