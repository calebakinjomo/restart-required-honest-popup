#!/usr/bin/env python3
"""Writes the honest restart popup line to /output/entry.txt.

Deterministic: the same single line on every run, no network, no clock."""

import os

ENTRY = "Restart required to install updates. Your 3-hour render was at 99% — it waited for this. Restarting in 10 seconds. [Restart now] [Restart now, but slower]"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
