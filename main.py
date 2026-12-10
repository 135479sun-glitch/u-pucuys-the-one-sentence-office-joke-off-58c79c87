#!/usr/bin/env python3
"""Write one original office-life joke to /output/entry.txt.

The joke is a single sentence about office life: a named coworker, a
physical object, and a concrete consequence. This program resolves the
output directory from MAKEFUN_OUTPUT_DIR (falling back to /output),
writes the line as UTF-8 text, and makes the file it creates readable.
"""

import os
import sys

LINE = (
    "Priya from HR keeps the office's only working pen locked in her desk, "
    "and borrowing it now requires a form, a witness, and a small ceremony."
)


def check_line(line: str) -> None:
    """Fail loudly if the line would not pass the competition gate."""
    if not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if len(line) != 140:
        raise ValueError(f"entry line is {len(line)} chars, expected 140")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry line is {len(line)} chars, must be 1-199")
    if "  " in line:
        raise ValueError("entry line contains a double space")
    if line != line.strip():
        raise ValueError("entry line has leading or trailing whitespace")
    # Exactly one sentence: a single terminal full stop, at the very end,
    # and no other sentence-ending punctuation anywhere in the line.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry line must be exactly one sentence")
    if any(mark in line for mark in ("!", "?", ";", ":", "\n", "\r")):
        raise ValueError("entry line contains extra punctuation or a newline")


def main() -> int:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    expected = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(expected)
    os.chmod(path, 0o644)
    # Read the file back and verify byte for byte what we meant to write.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != expected:
        raise ValueError("entry.txt does not match the intended line")
    check_line(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
