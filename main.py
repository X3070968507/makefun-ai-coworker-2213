#!/usr/bin/env python3
"""Write exactly one funny line about working with an AI coworker.

The line is written as a single UTF-8 line (1-120 characters) to
/output/entry.txt, falling back to ./output/entry.txt when /output
is not writable. Standard library only.
"""

import os
import sys

LINE = "My AI coworker has infinite enthusiasm — it replied 'Great question!' to my sneeze."


def validate(line: str) -> str:
    """Return the line if it is a single line of 1-120 characters."""
    if not isinstance(line, str):
        raise TypeError("line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(line)}")
    # Must be encodable as UTF-8 (it will be written as UTF-8).
    line.encode("utf-8")
    return line


def write_entry(line: str = LINE) -> str:
    """Write the validated line and return the path written."""
    validate(line)
    payload = line + "\n"
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(primary, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
        return primary
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        fallback = os.path.join(fallback_dir, "entry.txt")
        with open(fallback, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
        return fallback


def main() -> int:
    path = write_entry()
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
