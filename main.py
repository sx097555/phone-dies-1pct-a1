#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest — entry.

Writes a single funny line about the moment a phone dies at 1%
battery to /output/entry.txt. Standard library only.
"""

import os

LINE = (
    "At 1% I typed 'I love you, Mum' one letter per second "
    "\u2014 then it died, so now she thinks I've been "
    "kidnapped by a charger."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
