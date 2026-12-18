#!/usr/bin/env python3
"""Grandma's one-liner, written to /output/entry.txt.

The gate is a single line of at most 120 characters with no
trailing newline. Locally, without /output, the line is written
to ./output/entry.txt beside this script instead.
"""

import os

JOKE = (
    "Your grandpa says I text too much, so I texted him from the "
    "next room. He replied, 'Who is this?' Love, Grandma"
)


def where_to_write():
    # Grader first, local fallback second.
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    assert 1 <= len(JOKE) <= 120 and "\n" not in JOKE
    folder = where_to_write()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8", newline="") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
