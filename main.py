#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes the office printer's one-line comeback to /output/entry.txt.
The line is the printer itself answering the jams, the cryptic error
codes and the thumps -- weary, literal, faintly passive-aggressive,
and counted to the sheet.
"""

import os

MAX_CHARS = 240

LINE = (
    "In nine years I have swallowed 47,213 sheets and choked on 312. "
    "You loaded every one of them crooked. "
    "Stop hitting me \u2014 I am a printer, not a pi\u00f1ata."
)


def validate(line: str) -> str:
    """The gate only accepts 1-240 characters of non-blank UTF-8 text."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, must be 1-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(LINE))


if __name__ == "__main__":
    main()
