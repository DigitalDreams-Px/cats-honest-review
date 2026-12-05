#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

A cat reviews its human in a single line: the food arrives on time and
the lap is warm, but the human keeps locking the bathroom door as if the
cat's rent - paid daily in headbutts - does not count.

Writes the review to /output/entry.txt. The gate allows 1 to 120
characters of UTF-8 text, not only whitespace.
"""

import os

LINE = "Two stars: food on time, lap warm, but he locks the bathroom door like my headbutt rent doesn't count."


def main():
    if not 1 <= len(LINE) <= 120:
        raise SystemExit("review is %d chars, gate needs 1-120" % len(LINE))
    if "\n" in LINE or LINE != LINE.strip():
        raise SystemExit("review must be one clean line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and confirm exactly what the gate will see.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("written entry differs from the review")


if __name__ == "__main__":
    main()
