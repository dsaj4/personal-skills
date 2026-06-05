# Encoding Notes

Use this only for mojibake, BOM, UnicodeDecodeError, wrong output encoding, or cross-language text IO.

## Separate Three Things

- File bytes: what is stored on disk.
- Program decoding: how a tool converts bytes to text.
- Terminal display: how text is rendered in the shell.

Garbled terminal output does not prove the file is damaged.

## Common Encodings

| Encoding | Notes |
|---|---|
| UTF-8 | Preferred for new text files |
| UTF-8 with BOM | Common from Windows tools; Python can read with `utf-8-sig` |
| UTF-16LE | Common in older Windows/PowerShell outputs |
| GBK/CP936 | Common for Simplified Chinese legacy text |

## Probe Before Rewriting

Use:

```powershell
python .\skill\scripts\inspect_encoding.py '<path>'
```

Check BOM, first bytes, and successful decode previews.

## Python

Prefer explicit encodings:

```python
from pathlib import Path

text = Path(path).read_text(encoding="utf-8")
Path(path).write_text(text, encoding="utf-8", newline="\n")
```

For UTF-8 BOM:

```python
text = Path(path).read_text(encoding="utf-8-sig")
```

For uncertain legacy files, inspect first. Use `errors="replace"` only for preview or recovery, not silent normal operation.

## Node

Node `fs.readFile(path, "utf8")` expects UTF-8. For other encodings, inspect bytes or use an encoding library. Do not assume GBK text is valid UTF-8.

## PowerShell

PowerShell versions differ in default file output encoding. When writing content that must be portable, specify encoding:

```powershell
Set-Content -LiteralPath $path -Value $text -Encoding utf8
```

When diagnosing profile or terminal output noise, rerun with:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -Command "<command>"
```

## Conversion Rule

Do not convert or rewrite user files until:

1. The source encoding is identified well enough.
2. The target encoding is explicit.
3. The original bytes are backed up or the user requested conversion.
