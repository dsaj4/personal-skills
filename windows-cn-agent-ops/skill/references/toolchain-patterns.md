# Toolchain Patterns

Use this for tool-specific command boundaries.

## PowerShell

Safe invocation:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\script.ps1
```

Probe:

```powershell
$PSVersionTable
[Console]::OutputEncoding
$OutputEncoding
```

Common failure:
- Profile warnings pollute output.
- `-Path` treats characters as wildcards.

## cmd

Use cmd only when the target tool requires it. Avoid cmd for path-heavy filesystem operations.

Probe:

```powershell
cmd /c chcp
```

Common failure:
- Different quoting and code page behavior from PowerShell.

## Python

Safe invocation:

```powershell
python .\script.py --input '<path>'
```

Probe:

```powershell
python -c "import sys,locale; print(sys.getdefaultencoding()); print(locale.getpreferredencoding(False))"
```

Common failure:
- Implicit text encoding.
- Backslash escapes in hard-coded paths.

## Node

Safe subprocess:

```js
import { spawn } from "node:child_process";
spawn(command, args, { stdio: "inherit", shell: false });
```

Common failure:
- `exec` shell string parsing fails on spaces, quotes, brackets, or non-ASCII paths.

## Git

Probe:

```powershell
git config --get core.quotepath
git status --short
```

Common failure:
- Escaped display is misread as path corruption.

## rg

Safe search:

```powershell
rg --fixed-strings -- '<pattern>' '<path>'
```

Common failure:
- Pattern parsed as an option.
- Shell consumes quotes or special characters.

## ffmpeg

Safe invocation:

```powershell
ffmpeg -i '<input path>' '<output path>'
```

Common failure:
- Paths generated through another shell lose quoting.
- Output file extension or parent path is wrong.

## npm and pnpm

When package scripts call tools with paths, inspect the script body. A command that works in PowerShell may fail inside npm because it is executed through a different shell.

Prefer moving complex path handling into Node scripts that receive arguments.
