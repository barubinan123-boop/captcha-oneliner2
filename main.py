#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner - make.fun bounty entry.

Writes a single line, spoken by a CAPTCHA challenge to a human
trying to prove they are not a robot, to /output/entry.txt.
"""

import os

# The entry: one line, in the CAPTCHA's own voice - polite, suspicious,
# faintly smug. Kevin failed 7 times since March; his mother passed in 4s.
ENTRY_LINE = (
    "Kevin, I have watched you fail this test 7 times since March. "
    "Your own mother passed it in 4 seconds."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(line: str) -> str:
    """The gate allows UTF-8 text of 1-200 chars, one line, not only spaces."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the 200 limit")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(line) + "\n")


def main() -> None:
    write_entry(ENTRY_LINE)


if __name__ == "__main__":
    main()
