#!/usr/bin/env python3
"""Phone battery at 3%, <=25 words."""
import os

ENTRY = (
    "Three percent left, and you spent forty of me watching a man "
    "review gas-station sushi. Charge me, or bury me with honors."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
