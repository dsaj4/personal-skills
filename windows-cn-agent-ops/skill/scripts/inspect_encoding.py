#!/usr/bin/env python3
import argparse
import binascii
import sys
from pathlib import Path


DECODERS = [
    ("utf-8", "utf-8"),
    ("utf-8-sig", "utf-8-sig"),
    ("utf-16-le", "utf-16-le"),
    ("utf-16-be", "utf-16-be"),
    ("gbk", "gbk"),
]

BOMS = [
    ("utf-8-sig", b"\xef\xbb\xbf"),
    ("utf-16-le", b"\xff\xfe"),
    ("utf-16-be", b"\xfe\xff"),
]


def preview(text: str, limit: int = 160) -> str:
    text = text.replace("\r", "\\r").replace("\n", "\\n")
    return text[:limit]


def emit(message: str) -> None:
    try:
        print(message)
    except UnicodeEncodeError:
        safe = message.encode(sys.stdout.encoding or "utf-8", errors="backslashreplace")
        print(safe.decode(sys.stdout.encoding or "utf-8", errors="replace"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect likely text encodings without modifying a file.")
    parser.add_argument("path", help="File path to inspect")
    parser.add_argument("--bytes", type=int, default=4096, help="Number of bytes to sample")
    args = parser.parse_args()

    path = Path(args.path)
    emit(f"path: {path}")
    emit(f"absolute: {path.resolve() if path.exists() else path.absolute()}")
    emit(f"exists: {path.exists()}")
    if not path.exists():
        return 2
    if not path.is_file():
        emit("is_file: false")
        return 2

    data = path.read_bytes()
    sample = data[: max(args.bytes, 0)]
    emit(f"size: {len(data)}")
    emit(f"sample_size: {len(sample)}")
    emit(f"first_bytes_hex: {binascii.hexlify(sample[:32]).decode('ascii')}")

    found_bom = [name for name, bom in BOMS if data.startswith(bom)]
    emit(f"bom: {', '.join(found_bom) if found_bom else 'none'}")

    for label, encoding in DECODERS:
        try:
            text = sample.decode(encoding)
            emit(f"decode {label}: ok | preview: {preview(text)}")
        except UnicodeDecodeError as exc:
            emit(f"decode {label}: fail | {exc}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
