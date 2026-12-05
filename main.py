"""Publish the one-emoji entry for the market today.

The entry itself lives in entry.txt next to this script: a single emoji
and nothing else. This program copies those bytes untouched into the
directory named by MAKEFUN_OUTPUT_DIR (falling back to /output), so the
finished entry appears there as entry.txt.

Standard library only, so it runs on the grading server as-is.
"""

import os
from pathlib import Path


def entry_source() -> Path:
    """Return the entry text shipped beside this script."""
    return Path(__file__).resolve().parent / "entry.txt"


def output_directory() -> Path:
    """Return the output directory from the environment, or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy entry.txt byte for byte into the output directory.

    Fail fast when the entry breaks the sealed scorer's gate (RULES.txt:
    one emoji, 1 to 280 characters, not only white space).
    """
    payload = entry_source().read_bytes()
    text = payload.decode("utf-8")
    line = text[:-1] if text.endswith("\n") else text
    if not 1 <= len(line) <= 280 or "\n" in line or not line.strip():
        raise SystemExit("entry fails the 1-280 single-line gate")
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
