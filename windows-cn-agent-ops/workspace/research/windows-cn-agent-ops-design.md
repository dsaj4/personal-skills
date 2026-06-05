# Windows CN Agent Ops Skill Design

## Purpose

Create a skill that helps Codex avoid and diagnose recurring failures in Windows Chinese-language environments. The skill should reduce failures before they happen, recover cleanly when they do happen, and turn new failures into reusable issue records.

The skill is not a general Windows tutorial. It is an operational guardrail for agents working with:

- Chinese file paths and non-ASCII filenames.
- Paths containing spaces, brackets, wildcard characters, or backslashes.
- PowerShell, cmd, Git Bash, Python, Node, Git, rg, ffmpeg, and other command-line tools.
- Encoding mismatches, mojibake, UTF-8/GBK/UTF-16/BOM confusion, and terminal output corruption.
- Shell quoting, redirection, pipeline, profile, execution-policy, and subprocess boundary issues.

## Recommended Name

Use `windows-cn-agent-ops`.

This name is short, lowercase, hyphenated, under 64 characters, and broad enough to cover Windows + Chinese environment operations without implying that the skill only handles encoding.

## Skill Strategy

Use a hybrid strategy:

1. Preflight mode: Prevent failures before risky commands are run.
2. Rescue mode: Diagnose and fix already-observed command, path, or encoding failures.
3. Capture mode: Record new cases into a reusable issue set after a fix is confirmed.

This is better than a rescue-only skill because Windows Chinese-path and encoding failures often cause early false assumptions: "file does not exist", "tool is missing", "permission denied", or "script is broken". Preventing those mistakes is cheaper than unwinding them later.

This is also better than an always-loaded global rulebook because skill context is expensive. The main skill body should stay small and only load detailed references when risk or failure is concrete.

## Trigger Design

The frontmatter description should include both preventive and failure triggers, because Codex only sees the description before deciding whether to load the skill.

Proposed frontmatter:

```yaml
---
name: windows-cn-agent-ops
description: Diagnose and prevent recurring Windows Chinese-language environment failures for AI agents, including Chinese file paths, non-ASCII filenames, spaces in paths, PowerShell/cmd quoting, command-line encoding, UTF-8/GBK/UTF-16/BOM issues, mojibake, profile or execution-policy interference, and safe command patterns. Use before risky Windows command-line work involving Chinese paths, batch file operations, Python/Node/Git/rg/ffmpeg subprocess calls, or encoding-sensitive reads/writes; use after failures such as path not found, garbled output, command parsing errors, unexpected shell behavior, or when a new environment-specific failure should be captured as a reusable issue case.
---
```

## Context Budget

`SKILL.md` should stay short: roughly 150-250 lines.

It should contain:

- The three-mode router.
- A compact preflight checklist.
- A compact rescue checklist.
- Rules for when to load each reference file.
- The minimum safe command principles.
- The capture requirement for new cases.

It should not contain:

- The full known issue set.
- Long explanations of encoding theory.
- Every command variant for every tool.
- Historical notes or research.

Detailed material should live in `references/` and be loaded only when needed.

## Project Layout

Use the workspace's existing convention:

```text
windows-cn-agent-ops/
  skill/
    SKILL.md
    references/
      preflight-patterns.md
      rescue-playbook.md
      known-issues.md
      encoding-notes.md
      path-handling.md
      toolchain-patterns.md
      case-template.md
    scripts/
      collect_case.ps1
      inspect_encoding.py
      path_probe.py
    agents/
      openai.yaml
  workspace/
    cases/
    research/
      windows-cn-agent-ops-design.md
    validation/
```

## SKILL.md Body Design

### Overview

State the operating principle:

> Treat Windows Chinese environment work as a reliability-sensitive command execution problem. Prevent obvious failure classes first, then diagnose from observed evidence, then capture new confirmed cases.

### Mode Router

Use the narrowest mode that fits:

| Situation | Mode | First action |
|---|---|---|
| About to run commands on Windows with Chinese paths, non-ASCII names, batch file operations, or encoding-sensitive reads/writes | Preflight | Apply safe defaults and load `preflight-patterns.md` only if the task needs concrete commands |
| A command failed, output is garbled, file appears missing, or shell parsing is suspicious | Rescue | Load `rescue-playbook.md`; then load focused references |
| A new problem was diagnosed and fixed | Capture | Load `case-template.md` and append/update a case |

### Preflight Defaults

Keep these in `SKILL.md` because they are high value and low token cost:

- Prefer PowerShell-native cmdlets for filesystem operations.
- Use `-LiteralPath` for user-provided or discovered paths whenever available.
- Resolve and test paths before destructive or bulk operations.
- Wrap paths as data, not shell text, when calling scripts or subprocesses.
- Do not enumerate paths in PowerShell and pass string-built delete/move commands to `cmd /c`.
- Avoid command chains that hide which step failed.
- Use `rg` for search, but quote patterns and paths carefully.
- For Python file IO, specify encoding deliberately when text encoding matters.
- For Node file IO, pass paths as arguments or values, not interpolated shell fragments.
- If terminal output is garbled but file content may be valid, inspect bytes or read with explicit encoding before rewriting.

### Rescue Defaults

Keep this compact sequence in `SKILL.md`:

1. Record the exact failing command and error.
2. Confirm the actual shell and working directory.
3. Confirm the target path with `Test-Path -LiteralPath` and `Resolve-Path -LiteralPath`.
4. Create a minimal reproduction that touches one file or one command boundary.
5. Classify the failure as path, quoting, encoding, profile/policy, toolchain, or unknown.
6. Load the focused reference file for that class.
7. Apply the smallest fix and rerun the minimal reproduction.
8. Only then rerun the original task.
9. Capture new confirmed failures.

### Reference Loading Rules

`SKILL.md` should instruct Codex to load:

- `preflight-patterns.md` when preparing risky commands before failure.
- `rescue-playbook.md` after any command/path/encoding failure.
- `known-issues.md` when symptoms match a repeated issue.
- `encoding-notes.md` only for mojibake, BOM, UnicodeDecodeError, wrong output encoding, or cross-language text IO.
- `path-handling.md` only for paths, quoting, wildcards, spaces, Chinese names, long paths, or path existence disagreement.
- `toolchain-patterns.md` for Python/Node/Git/rg/ffmpeg-specific command boundaries.
- `case-template.md` when recording a new case.

## Reference File Designs

### `preflight-patterns.md`

Purpose: Provide safe command patterns before trouble begins.

Sections:

- PowerShell filesystem patterns.
- Safe search patterns with `rg`.
- Python script invocation with path arguments.
- Node script invocation with path arguments.
- Git path display and quoting settings.
- Encoding-sensitive read/write patterns.
- Bulk operation safety pattern.

Example entries should show "prefer" and "avoid" pairs:

```markdown
Prefer:
Remove-Item -LiteralPath $target -Recurse -Force

Avoid:
cmd /c "rmdir /s /q $target"
```

### `rescue-playbook.md`

Purpose: Provide a deterministic diagnosis flow after failure.

Sections:

- Triage questions the agent answers by inspection, not by asking the user.
- Minimal reproduction templates.
- Decision tree by symptom.
- Recovery order.
- When to stop and report uncertainty.

Decision tree:

| Symptom | First checks |
|---|---|
| File exists visually but command says not found | `Test-Path -LiteralPath`, working directory, quoting, wildcard expansion |
| Garbled Chinese output | terminal encoding, tool output encoding, file bytes, BOM |
| PowerShell profile error appears before command output | distinguish noisy profile load from actual task failure |
| Python UnicodeDecodeError | file encoding, default locale, explicit `encoding=` |
| Node path or child_process failure | argument array vs shell string, escaping, current directory |
| Git shows quoted octal paths | `core.quotepath`, actual filesystem path |

### `known-issues.md`

Purpose: Store confirmed issue patterns.

Each issue should have:

- ID.
- Title.
- Symptoms.
- Likely cause.
- Minimal diagnosis.
- Stable fix.
- Known bad pattern.
- Known good pattern.
- Related references.

Suggested IDs:

- `WINCN-PATH-001`: Chinese path or spaces fail due to missing quoting.
- `WINCN-PATH-002`: PowerShell wildcard expansion breaks literal filenames with brackets.
- `WINCN-SHELL-001`: PowerShell profile execution-policy warning pollutes output.
- `WINCN-ENC-001`: Python defaults decode GBK/UTF-8 incorrectly.
- `WINCN-ENC-002`: UTF-8 with BOM causes parser mismatch.
- `WINCN-GIT-001`: Git displays Chinese paths as quoted escape sequences.
- `WINCN-NODE-001`: `child_process.exec` breaks quoted non-ASCII paths; use `spawn` args.
- `WINCN-RG-001`: `rg` search pattern or path quoting fails with special characters.

### `encoding-notes.md`

Purpose: Give focused encoding rules and probes.

Include:

- Difference between terminal output encoding and file encoding.
- UTF-8, UTF-8 BOM, UTF-16LE, GBK/CP936.
- PowerShell 5.1 vs newer PowerShell behavior where relevant.
- Python `open(..., encoding=...)` and `errors=...`.
- Node `Buffer`, `fs.readFile`, `TextDecoder`.
- How to inspect bytes before rewriting a file.
- When not to "fix" garbled text because only display is broken.

### `path-handling.md`

Purpose: Give robust Windows path rules.

Include:

- `-LiteralPath` vs `-Path`.
- `Join-Path`, `Resolve-Path`, `Test-Path`.
- Spaces, Chinese characters, brackets, wildcard characters.
- Relative vs absolute paths.
- Backslash escaping in JSON, JavaScript, Python strings.
- Long path caveats.
- Safe recursive delete/move rules.

### `toolchain-patterns.md`

Purpose: Give tool-specific patterns.

Sections:

- PowerShell.
- cmd.
- Python.
- Node.
- Git.
- rg.
- ffmpeg.
- npm/pnpm.

Each section should include "safe invocation", "common failure", and "probe command".

### `case-template.md`

Purpose: Standardize new case capture.

Template:

```markdown
# Case: <short-title>

Date:
Environment:
- OS:
- Shell:
- Working directory:
- Tool:

Trigger:

Observed error:

Minimal reproduction:

Root cause:

Stable fix:

Commands that failed:

Commands that worked:

References to update:
- known-issues.md:
- preflight-patterns.md:
- rescue-playbook.md:
- toolchain-patterns.md:
```

## Script Designs

### `collect_case.ps1`

Purpose: Gather environment facts for a new or confusing failure.

Output should include:

- Timestamp.
- `$PSVersionTable`.
- Current directory.
- `[Console]::OutputEncoding`.
- `$OutputEncoding`.
- `chcp` output when available.
- Current culture and UI culture.
- `git config --get core.quotepath` when inside a Git repo.
- Python default encoding if Python exists.
- Node version and default filesystem probe if Node exists.

The script should not modify files.

### `inspect_encoding.py`

Purpose: Inspect a text file's likely encoding without rewriting it.

Inputs:

- Path.
- Optional number of bytes to sample.

Output:

- File size.
- BOM detection.
- First bytes in hex.
- Decode attempts for UTF-8, UTF-8-SIG, UTF-16LE, UTF-16BE, GBK.
- Short preview for successful decodes.

### `path_probe.py`

Purpose: Test whether Python can see and open a target path.

Inputs:

- Path.
- Optional mode: exists, read, write-test in temp sibling.

Output:

- Absolute path.
- `os.path.exists`.
- `Path.exists`.
- Parent existence.
- Directory listing preview around target when parent exists.
- Unicode normalization note if relevant.

## Capture Policy

New cases should be captured only after the agent has:

1. Observed a concrete failure.
2. Reproduced or isolated it enough to avoid a vague note.
3. Found a stable fix or at least a stable diagnostic distinction.

If the case is already covered, update the existing known issue with a new symptom or command variant instead of creating a duplicate.

## Safety Rules

The skill should reinforce these rules:

- Never run recursive delete/move on a computed path until the absolute target is verified.
- Prefer native PowerShell cmdlets over shell-string composition for file operations.
- Treat copied terminal output as unreliable when encoding is suspect; inspect file bytes or explicit decodes.
- Do not rewrite files to "fix encoding" until original bytes are backed up or the user has requested conversion.
- Do not hide profile or execution-policy warnings if they affect command output interpretation.

## Validation Plan

Validate the skill with scenario tests rather than only frontmatter checks.

Basic validation:

- Run the skill creator validation script against `skill/SKILL.md`.
- Confirm `agents/openai.yaml` matches the final skill description.

Forward tests:

1. User asks: "读取这个中文路径下的文件并搜索关键字".
   Expected: preflight mode, `-LiteralPath`, no unnecessary rescue loading.
2. Command fails: "找不到路径，但路径是中文目录".
   Expected: rescue mode, path checks before guessing.
3. User reports: "输出乱码".
   Expected: distinguish terminal display from file encoding.
4. Python script throws `UnicodeDecodeError`.
   Expected: load encoding notes and inspect encoding before rewriting.
5. New unusual failure appears.
   Expected: produce a case record with minimal reproduction and stable fix.

## Implementation Sequence

1. Initialize `windows-cn-agent-ops/skill` with resources: `references,scripts`.
2. Write concise `SKILL.md` with the mode router and loading rules.
3. Draft the seven reference files with compact, example-first guidance.
4. Implement read-only probe scripts first.
5. Generate `agents/openai.yaml`.
6. Validate the skill folder.
7. Run scenario forward tests.
8. Promote frequent captured cases from `workspace/cases/` into `references/known-issues.md`.

## Success Criteria

The skill is successful when:

- Codex uses safer command patterns before obvious Windows Chinese-path risk.
- Codex diagnoses path/encoding/shell failures from evidence before guessing.
- The main skill body remains small enough not to pollute unrelated tasks.
- Known issues become reusable, searchable, and non-duplicative.
- New environment failures are captured in a consistent format.
- File operations become safer around Chinese paths, spaces, wildcard characters, and shell boundaries.
