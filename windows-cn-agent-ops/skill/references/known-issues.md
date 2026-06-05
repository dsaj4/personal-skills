# Known Issues

Use this file as a compact issue set. Add only confirmed, reusable cases.

## WINCN-PATH-001 Chinese path or spaces fail due to shell-string quoting

Symptoms:
- Command reports path not found.
- Path exists in Explorer or `Test-Path`.
- Failure appears after composing one command string.

Likely cause:
- The path was interpolated into a shell string without reliable quoting.
- A subprocess crossed from PowerShell to cmd or another shell.

Diagnosis:

```powershell
Test-Path -LiteralPath '<path>'
Resolve-Path -LiteralPath '<path>'
```

Stable fix:
- Use PowerShell cmdlets with `-LiteralPath`.
- Pass paths as arguments to Python/Node subprocesses.
- Avoid `cmd /c` for file operations.

Known bad:

```powershell
cmd /c "type E:\Project\中文 目录\a.txt"
```

Known good:

```powershell
Get-Content -LiteralPath 'E:\Project\中文 目录\a.txt' -Raw
```

## WINCN-PATH-002 Brackets or wildcard characters are treated as patterns

Symptoms:
- A literal filename like `file[1].txt` fails or matches unexpected files.
- `-Path` behaves differently from visual expectation.

Likely cause:
- PowerShell wildcard expansion.

Stable fix:
- Use `-LiteralPath` for literal filenames.

Known good:

```powershell
Get-Item -LiteralPath 'E:\Project\中文\[demo]\file[1].txt'
```

## WINCN-PATH-003 New-Item does not support LiteralPath in Windows PowerShell 5.1

Symptoms:
- `New-Item : A parameter cannot be found that matches parameter name 'LiteralPath'.`
- The agent tried to apply the `-LiteralPath` rule to a creation command.

Likely cause:
- Windows PowerShell 5.1 `New-Item` supports `-Path`, not `-LiteralPath`.

Diagnosis:

```powershell
Get-Help New-Item -Parameter LiteralPath
```

Stable fix:
- Use `New-Item -Path $dir` when the path is held as a variable.
- Use `[System.IO.Directory]::CreateDirectory($dir)` for literal directory creation.
- Continue using `-LiteralPath` for supported existing-path operations such as `Get-Item`, `Test-Path`, `Remove-Item`, and `Set-Content`.

Known bad:

```powershell
New-Item -ItemType Directory -Force -LiteralPath $dir
```

Known good:

```powershell
New-Item -ItemType Directory -Force -Path $dir
[System.IO.Directory]::CreateDirectory($dir) | Out-Null
```

## WINCN-SHELL-001 PowerShell profile or execution-policy warning pollutes output

Symptoms:
- A profile warning appears before every command output.
- The requested command may still have succeeded.

Likely cause:
- PowerShell loads a profile that cannot run under current execution policy.

Diagnosis:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -Command "Get-Location"
```

Stable fix:
- Use `-NoProfile` for diagnostic commands when profile noise matters.
- Do not treat profile noise as the task command's failure unless exit behavior proves it.

## WINCN-ENC-001 Python decodes file with the wrong default encoding

Symptoms:
- `UnicodeDecodeError`.
- Chinese text becomes mojibake.
- Works on one machine but not another.

Likely cause:
- Python default encoding or locale does not match the file.

Diagnosis:

```powershell
python .\skill\scripts\inspect_encoding.py '<path>'
```

Stable fix:
- Use `Path(path).read_text(encoding='utf-8')` for known UTF-8 files.
- Use an explicit legacy encoding such as `gbk` only after evidence.

## WINCN-ENC-002 UTF-8 BOM causes parser mismatch

Symptoms:
- First key or token contains an invisible prefix.
- JSON/CSV/YAML parser reports unexpected first character.

Likely cause:
- File begins with UTF-8 BOM.

Stable fix:
- Read with `utf-8-sig` in Python when BOM is expected.

```python
text = Path(path).read_text(encoding="utf-8-sig")
```

## WINCN-GIT-001 Git displays Chinese paths as escaped sequences

Symptoms:
- `git status` shows quoted escape sequences instead of Chinese characters.
- Files are otherwise accessible.

Likely cause:
- `core.quotepath` display behavior.

Diagnosis:

```powershell
git config --get core.quotepath
```

Stable fix:

```powershell
git config core.quotepath false
```

Do not infer filesystem corruption from escaped display alone.

## WINCN-NODE-001 Node `child_process.exec` breaks path-bearing commands

Symptoms:
- A command works manually but fails from Node.
- Failures cluster around spaces, quotes, Chinese characters, or brackets.

Likely cause:
- `exec` sends one shell string through shell parsing.

Stable fix:
- Use `spawn` or `execFile` with an argument array and `shell: false`.

## WINCN-RG-001 rg pattern or path is parsed as an option

Symptoms:
- `rg` complains about flags or cannot parse a pattern.
- Search pattern starts with `-` or includes shell-sensitive characters.

Stable fix:

```powershell
rg --fixed-strings -- '<pattern>' '<path>'
```
