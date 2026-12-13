#!/usr/bin/env python3
"""Writes the one-line entry to /output/entry.txt (gate: 1-200 chars, UTF-8)."""
import os

LINE = (
    "Great idea in the all-hands — shame it's mine from Tuesday. "
    "You were the meeting that could've been an email, and nobody opened it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
