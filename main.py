#!/usr/bin/env python3
"""Write the phone's excuse for dying at 1% battery to /output/entry.txt."""

import os

ENTRY = (
    "I'm not dying at 1%. I'm entering witness protection: I saw "
    "that 3 a.m. text to your ex, and I won't testify."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
