# Preflight Patterns

Use these patterns before risky Windows command-line work involving Chinese paths, spaces, non-ASCII names, shell boundaries, or encoding-sensitive text.

## PowerShell Filesystem

Prefer literal path cmdlets:

```powershell
$target = 'E:\Project\示例 目录\文件[1].txt'
Test-Path -LiteralPath $target
Get-Item -LiteralPath $target
Get-Content -LiteralPath $target -Raw
```

Creation is different: Windows PowerShell 5.1 `New-Item` does not support `-LiteralPath`. For a literal directory path held in a variable, use `-Path` with the variable or use .NET APIs.

```powershell
$dir = 'E:\Project\示例 目录'
New-Item -ItemType Directory -Force -Path $dir

[System.IO.Directory]::CreateDirectory($dir) | Out-Null
```

For recursive search:

```powershell
Get-ChildItem -LiteralPath $root -Recurse -File
```

For destructive operations, verify first:

```powershell
$resolved = Resolve-Path -LiteralPath $target
$resolved.Path
Remove-Item -LiteralPath $resolved.Path -Recurse -Force
```

Avoid:

```powershell
cmd /c "rmdir /s /q $target"
Remove-Item -Path $target -Recurse -Force
New-Item -ItemType Directory -Force -LiteralPath $target
```

## Search With rg

Prefer:

```powershell
rg --fixed-strings -- '关键字' 'E:\Project\中文 目录'
rg --files 'E:\Project\中文 目录'
```

Use `--` before patterns that may start with `-`.

Avoid building command strings when a path contains spaces, brackets, or non-ASCII characters.

## Python Invocation

Pass paths as arguments:

```powershell
python .\script.py --input 'E:\Project\中文 目录\input.txt'
```

Inside Python:

```python
from pathlib import Path
path = Path(args.input)
text = path.read_text(encoding="utf-8")
```

When encoding is unknown, inspect first instead of guessing.

## Node Invocation

Prefer argument arrays:

```js
import { spawn } from "node:child_process";

spawn("python", ["script.py", "--input", inputPath], {
  stdio: "inherit",
  shell: false,
});
```

Avoid `exec("python script.py " + inputPath)` for path-bearing commands.

## Git

When Git displays escaped non-ASCII paths, check:

```powershell
git config --get core.quotepath
git status --short
```

To make display friendlier in a repository:

```powershell
git config core.quotepath false
```

Do not assume escaped display means the filesystem path is wrong.

## Encoding-Sensitive IO

Before reading or rewriting unknown text:

```powershell
python .\skill\scripts\inspect_encoding.py 'E:\Project\中文.txt'
```

For PowerShell output files, prefer explicit encoding:

```powershell
Set-Content -LiteralPath $path -Value $text -Encoding utf8
```

For Python:

```python
Path(path).write_text(text, encoding="utf-8", newline="\n")
```

## Bulk Operation Pattern

Use a two-step approach:

1. Enumerate and print resolved targets.
2. Perform the operation only after confirming targets are inside the intended root.

```powershell
$root = Resolve-Path -LiteralPath 'E:\Project\中文 目录'
$items = Get-ChildItem -LiteralPath $root.Path -Recurse -File
$items | Select-Object -ExpandProperty FullName
```
