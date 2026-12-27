#!/usr/bin/env python3
"""Typing Dots, Then Nothing: The One-Liner Contest entry.

Writes one line (1-140 characters) to /output/entry.txt.
"""

import os
import tempfile

LINE = (
    "She typed, stopped, and I got it: I'm a draft people delete. "
    "I learned this reheating the same rice for the third time today."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def write_atomically(path: str, line: str) -> None:
    directory = os.path.dirname(path) or "."
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(line)
        # mkstemp creates the temp file with mode 0600; the grader reads
        # outputs as another user, so make it world-readable (0644)
        # before the atomic rename, otherwise entry.txt is unreadable.
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
        os.chmod(path, 0o644)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main() -> None:
    validate(LINE)
    try:
        write_atomically("/output/entry.txt", LINE)
    except OSError:
        write_atomically("./entry.txt", LINE)


if __name__ == "__main__":
    main()
