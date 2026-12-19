#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to entry.txt.

The joke is in the deadpan cause-and-effect: the reporter blames the app
for doing exactly what they just told it to do, and never notices.
"""

import os
from pathlib import Path

LINE = (
    "Bug: photo app deleted all 400 of my vacation pictures right after "
    "I freed up space by deleting the folder named 'All Vacation Photos'"
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if LINE != LINE.strip():
        raise ValueError("line must not have surrounding whitespace")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
