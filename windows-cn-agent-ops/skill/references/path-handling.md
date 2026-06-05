# Path Handling

Use this for path existence disagreement, Chinese paths, spaces, wildcard characters, long paths, quoting, or relative/absolute confusion.

## Literal Paths

PowerShell `-Path` can interpret wildcards. Use `-LiteralPath` for user-provided paths and filenames containing `[]`, `*`, `?`, or backticks.

```powershell
Test-Path -LiteralPath $path
Resolve-Path -LiteralPath $path
Get-Item -LiteralPath $path
```

Verify cmdlet support. Windows PowerShell 5.1 `New-Item` does not have `-LiteralPath`; use `New-Item -Path $dir` with a variable or `[System.IO.Directory]::CreateDirectory($dir)` for creation.

## Build Paths As Data

Prefer:

```powershell
$file = Join-Path -Path $root -ChildPath '子目录\文件.txt'
```

Avoid manual shell-string construction:

```powershell
$cmd = "type $root\子目录\文件.txt"
cmd /c $cmd
```

## Relative Paths

When a command fails, print the working directory:

```powershell
Get-Location
```

Then resolve the path:

```powershell
Resolve-Path -LiteralPath '.\相对路径'
```

## Backslashes In Languages

In Python and JavaScript string literals, backslashes can escape characters. Prefer raw strings, forward slashes where accepted, or path libraries.

Python:

```python
from pathlib import Path
path = Path(r"E:\Project\中文 目录\a.txt")
```

JavaScript:

```js
const path = String.raw`E:\Project\中文 目录\a.txt`;
```

Better: pass the path as an argument instead of hard-coding it.

## Long Paths

If a path is very long and ordinary tools fail, check whether the tool supports Windows long paths. Do not apply `\\?\` prefixes casually across tools; support varies.

## Safe Recursive Operations

Before recursive delete or move:

1. Resolve the intended root.
2. Resolve each target.
3. Confirm every target starts inside the intended root.
4. Use `-LiteralPath`.

Never pipe a list of paths into another shell for destructive operations.
