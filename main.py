#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes a single line - the houseplant's own performance review of its
caretaker - to /output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "Two stars: he waters me like a rumor, apologizes to the sun, "
    "and still expects a jungle on vibes and lukewarm tap water."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
