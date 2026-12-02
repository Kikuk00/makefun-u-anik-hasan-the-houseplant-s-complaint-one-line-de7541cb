#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

A thirsty houseplant texts its owner after a week without water.
Writes the single complaint line to output/entry.txt (next to this
file) and to /output/entry.txt (the grader's path, best effort).

Python 3.13, standard library only. Deterministic: the same line
every run, byte for byte.
"""

import os

LINE = (
    "Day seven. My soil is dust, my leaves are crisps, "
    "and you just bought another plant."
)

# The gate: 1-140 chars, at most 20 words, not only white space.
assert 1 <= len(LINE) <= 140, "line outside the 1-140 char gate"
assert len(LINE.split()) <= 20, "line over the 20-word cap"
assert LINE.strip(), "line is only white space"


def _write(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    _write(os.path.join(here, "output", "entry.txt"))
    try:
        _write("/output/entry.txt")
    except OSError:
        pass


if __name__ == "__main__":
    main()
