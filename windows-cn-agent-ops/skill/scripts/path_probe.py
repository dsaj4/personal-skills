#!/usr/bin/env python3
import argparse
import os
import sys
from pathlib import Path


def emit(message: str) -> None:
    try:
        print(message)
    except UnicodeEncodeError:
        safe = message.encode(sys.stdout.encoding or "utf-8", errors="backslashreplace")
        print(safe.decode(sys.stdout.encoding or "utf-8", errors="replace"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Probe Python visibility of a Windows path.")
    parser.add_argument("path", help="Path to inspect")
    parser.add_argument("--list-parent", action="store_true", help="List nearby parent entries")
    args = parser.parse_args()

    raw = args.path
    path = Path(raw)
    absolute = path.resolve() if path.exists() else path.absolute()

    emit(f"raw: {raw}")
    emit(f"cwd: {Path.cwd()}")
    emit(f"absolute: {absolute}")
    emit(f"os.path.exists: {os.path.exists(raw)}")
    emit(f"pathlib.exists: {path.exists()}")
    emit(f"is_file: {path.is_file()}")
    emit(f"is_dir: {path.is_dir()}")
    emit(f"parent: {path.parent}")
    emit(f"parent_exists: {path.parent.exists()}")

    if args.list_parent and path.parent.exists():
        emit("parent_entries:")
        for child in list(path.parent.iterdir())[:50]:
            marker = " <== target name match" if child.name == path.name else ""
            emit(f"- {child.name}{marker}")

    if path.is_file():
        try:
            with path.open("rb") as handle:
                chunk = handle.read(32)
            emit(f"read_first_32_bytes: ok ({len(chunk)} bytes)")
        except OSError as exc:
            emit(f"read_first_32_bytes: fail | {exc}")

    return 0 if path.exists() else 2


if __name__ == "__main__":
    raise SystemExit(main())
