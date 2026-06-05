# Rescue Playbook

Use this after a Windows command, path, shell, or encoding failure.

## Triage

Answer these from evidence:

- What exact command failed?
- Which shell ran it: PowerShell, cmd, Git Bash, Node child process, Python subprocess, or another tool?
- What was the working directory?
- Is the failing path absolute or relative?
- Does the path contain Chinese characters, spaces, brackets, wildcard characters, quotes, or backslashes?
- Is the error from the shell, the tool, the script, or a profile/policy message?
- Is the problem file content, terminal display, or subprocess output decoding?

## Minimal Reproduction

Path existence:

```powershell
$p = '<path>'
Test-Path -LiteralPath $p
Resolve-Path -LiteralPath $p
Get-Item -LiteralPath $p | Format-List FullName,Length,Mode
```

Encoding:

```powershell
python .\skill\scripts\inspect_encoding.py '<path>'
```

Python path visibility:

```powershell
python .\skill\scripts\path_probe.py '<path>'
```

Environment snapshot:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\skill\scripts\collect_case.ps1
```

## Decision Tree

| Symptom | First checks | Focused reference |
|---|---|---|
| File exists visually but command says not found | `Test-Path -LiteralPath`, `Resolve-Path -LiteralPath`, working directory, quoting | `path-handling.md` |
| Path works in PowerShell but fails in Python | `path_probe.py`, argument passing, backslash escaping | `path-handling.md`, `toolchain-patterns.md` |
| Chinese output is garbled | terminal encoding, file bytes, BOM, tool output encoding | `encoding-notes.md` |
| Python raises `UnicodeDecodeError` | source file encoding, default locale, explicit `encoding=` | `encoding-notes.md` |
| PowerShell profile error appears before output | rerun with `-NoProfile`, separate profile noise from task failure | `toolchain-patterns.md` |
| Git shows escaped Chinese filenames | `git config --get core.quotepath`, actual path checks | `toolchain-patterns.md` |
| Node child process fails with paths | `spawn`/`execFile` args vs `exec` shell string | `toolchain-patterns.md` |
| rg cannot find or parse search | quote pattern/path, use `--`, `--fixed-strings` | `toolchain-patterns.md` |

## Recovery Order

1. Make the smallest command that proves the suspected boundary.
2. Fix one boundary at a time: path, quoting, encoding, then tool-specific behavior.
3. Rerun the minimal reproduction.
4. Rerun the original command.
5. Capture a new case if the failure was not already represented in `known-issues.md`.

## Stop Conditions

Stop and report uncertainty when:

- The path cannot be verified by any available tool.
- The file may be binary or corrupted and the user did not request conversion.
- Fixing encoding would rewrite user data without a backup or explicit request.
- A destructive operation target cannot be bounded to the intended directory.
