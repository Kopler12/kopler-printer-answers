#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes the office printer's one-line comeback to /output/entry.txt.
The line is the printer itself answering the jams, the cryptic error
codes and the thumps -- weary, literal, faintly passive-aggressive,
and counted to the sheet.
"""

import os

LINE = (
    "In nine years I have swallowed 47,213 sheets and choked on 312. "
    "You loaded every one of them crooked. "
    "Stop hitting me \u2014 I am a printer, not a pi\u00f1ata."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
