#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope - make.fun program/v1 entry.

Writes one line (156 characters), a horoscope for a programmer on call,
to /output/entry.txt.

Deterministic: no input, no randomness, no network, standard library only.
The horoscope keeps the forecast voice until the last few words, where the
joke turns on the on-call engineer's own paranoia.
"""

import os

LINE = "Saturn stations over your on-call rotation this week: pager stays silent, dashboards stay green, and you'll spend the quiet convinced you broke the alerting."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
