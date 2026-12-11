#!/usr/bin/env python3
"""Writes the 2027 Bitcoin and AI line to /output/entry.txt.

Two hungry technologies, one electricity bill, zero volunteers.
"""

LINE = (
    "In 2027, Bitcoin will still be scarce, AI will still be hungry, "
    "and both will pretend the electricity bill is someone else's problem."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
