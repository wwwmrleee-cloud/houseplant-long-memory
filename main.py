"""The Houseplant's Long Memory — make.fun entry.

Writes the houseplant's one-line note to /output/entry.txt: polite on
the surface, cutting underneath, one concrete detail (dropped leaves),
one concrete number (14), and a reversal for the ending.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# zcode: concrete detail + concrete number + reversal.
# Polite opener ("Take your time"), the count kept in dropped leaves,
# and the sting lands in the last clause — never explained.
NOTE = "Take your time \u2014 I've only dropped 14 leaves learning to live without you."


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
