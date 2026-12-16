#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M. — make.fun entry
for u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.

Writes the chosen text to /output/entry.txt (no trailing newline: the gate
counts characters) and prints it to stdout. Python 3 stdlib only.
"""
from pathlib import Path

ENTRY = (
    "u up? i knocked a hair tie under the stove and i need it back "
    "immediately so i can lose it somewhere worse"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120 and "\n" not in ENTRY
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
