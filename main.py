#!/usr/bin/env python3
"""Writes the one-line entry to /output/entry.txt (gate: 1-200 chars, UTF-8)."""
import os

LINE = (
    "Boss, you presented my Tuesday idea in Friday's all-hands, "
    "then pinged me at 6pm Friday to ask if the meeting could've been an email. It was."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
