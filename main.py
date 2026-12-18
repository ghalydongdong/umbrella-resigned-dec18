#!/usr/bin/env python3
"""Entry text (<= 280 chars), written to /output/entry.txt."""
import os

PARTS = (
    "I didn't vanish at 7:42—I resigned, because you held me like a duel sword ",
    'and my eight ribs are rated for drizzle, not combat.',
)
ENTRY = "".join(PARTS)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
