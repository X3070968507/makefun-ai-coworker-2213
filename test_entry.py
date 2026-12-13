#!/usr/bin/env python3
"""Test that main.py writes a single UTF-8 line of 1-120 characters."""

import os
import subprocess
import sys
import tempfile


def test_entry() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as tmp:
        result = subprocess.run(
            [sys.executable, os.path.join(here, "main.py")],
            cwd=tmp,
            capture_output=True,
            text=True,
            timeout=30,
        )
        assert result.returncode == 0, result.stderr
        written = result.stdout.strip().splitlines()[-1].strip()
        candidates = [
            written,
            "/output/entry.txt",
            os.path.join(tmp, "output", "entry.txt"),
        ]
        path = next((p for p in candidates if os.path.isfile(p)), None)
        assert path is not None, f"entry.txt not found in {candidates}"

        with open(path, "rb") as fh:
            raw = fh.read()
        text = raw.decode("utf-8")  # raises if not valid UTF-8
        lines = text.splitlines()
        assert len(lines) == 1, f"expected exactly one line, got {lines!r}"
        line = lines[0]
        assert "\n" not in line and "\r" not in line
        assert 1 <= len(line) <= 120, f"line length {len(line)} out of 1-120"
        assert line == line.strip(), "line must not have leading/trailing spaces"
        assert raw.endswith(b"\n") and not raw.endswith(b"\n\n"), (
            "file must end with exactly one newline"
        )
        assert raw.count(b"\n") == 1, "file must contain exactly one newline"
        print(f"OK: {path}: {len(line)} chars: {line}")


if __name__ == "__main__":
    test_entry()
    print("All tests passed.")
