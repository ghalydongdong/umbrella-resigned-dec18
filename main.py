"""Writes the one-line excuse entry to the output file."""

import os

PARTS = (
    "I didn't vanish at 7:42—I resigned, because you held me like a duel sword ",
    "and my eight ribs are rated for drizzle, not combat.",
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("".join(PARTS))


if __name__ == "__main__":
    main()
