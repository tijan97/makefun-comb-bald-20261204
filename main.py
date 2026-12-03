#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes a single sales line (<=199 chars) to entry.txt in the output dir.
Stdlib only. No network, no input files.
"""

import os

ENTRY = (
    "Steel comb, $4, lifetime guarantee \u2014 for the hair that stayed, "
    "the beard you grew instead, and the hair that's merely fashionably late."
)


def main():
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
