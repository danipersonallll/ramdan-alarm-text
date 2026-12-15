#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one fresh, funny line — the text an alarm clock sends its
owner at 5 a.m. — to entry.txt in the output directory.
"""

import os
from pathlib import Path

LINE = (
    "It's 5 a.m. and your pillow has already filed a missing-person "
    "report, so get up and prove you're still alive."
)


MAX_CHARS = 140


def validate(line: str) -> None:
    """Guard the contest rules before anything is written."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line too long: {len(line)} > {MAX_CHARS} chars")
    if not line.endswith("."):
        raise ValueError("line must end with a period")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
