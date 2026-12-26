#!/usr/bin/env python3
"""Write the houseplant's one-sentence excuse to /output/entry.txt."""
import os
import sys

ENTRY = (
    "I survived your last three holidays on spite alone; this time you left "
    "me a teaspoon of water, a drawn blind, and a neighbour who lovingly "
    "watered the plastic fern."
)


def write_entry() -> None:
    targets = [os.path.join(os.sep, "output", "entry.txt")]
    targets.append(os.path.join(os.getcwd(), "output", "entry.txt"))
    for target in targets:
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY)
            return
        except OSError:
            continue


def main() -> int:
    write_entry()
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
