#!/usr/bin/env python3
"""Write one excuse, in the router's own voice, for dropping the connection.

The joke needs three things to land on a first read:
  1. A denial with a twist in it -- the router didn't drop you, it
     faked its own death to get out of the shift.
  2. Concrete, recognisable router misery: too many devices, the
     neighbour's microwave chewing up the 2.4 GHz band, and somebody
     streaming in 4K from the worst-signal room in the house.
  3. A quotable closer that re-reads the blinking red light everyone
     has stared at: it was never an error, it was acting.

The line is assembled from parts so each beat can be tightened on its
own, then checked against the competition gate (one line, English,
1-200 characters) before anything is written out.
"""

import os
import sys

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def build_excuse() -> str:
    """Assemble the router's excuse beat by beat."""
    # "didn't drop you" borrows breakup language, then the twist
    # escalates it: this was not a failure, it was an escape plan.
    confession = "I didn't drop you — I faked my own death."
    # The evidence, in ascending order of insult: the device count it
    # never agreed to, the microwave it cannot fight, and the 4K
    # stream demanded through two walls and a tiled room.
    grievances = "Thirty-eight devices, your neighbour's microwave, 4K from the bathroom..."
    # Punchline last, short enough to quote: the red light was a
    # performance, which retroactively explains every outage ever.
    punchline = "that red light was acting."
    return f"{confession} {grievances} {punchline}"


def check(line: str) -> None:
    """Fail loudly rather than submit something the gate would refuse."""
    if not line.strip():
        raise ValueError("excuse is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, limit is {MAX_CHARS}")
    if "http" in line.lower():
        raise ValueError("no links allowed")


def main() -> int:
    line = build_excuse()
    check(line)

    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)

    print(line)
    print(f"({len(line)} characters)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
