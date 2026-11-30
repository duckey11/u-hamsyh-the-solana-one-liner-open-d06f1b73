#!/usr/bin/env python3
"""Write the Solana one-liner entry to /output/entry.txt.

Deterministic: the same fixed line is written on every run.
Python standard library only, no network access.
"""

import os

ENTRY = (
    "Tip a street musician two cents on Solana and it lands before the "
    "last note fades, for less than a penny in fees."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
