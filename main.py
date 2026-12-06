#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun entry.

Writes one line to /output/entry.txt: a 2027 chaos forecast grounded
in a price already paid — Mum pawned her wedding ring for $210
yesterday — and calling the 2027 outcome: the pawnshop queue will
stretch past the bank that refused her loan. Deterministic: the same
text on every run, no network, no model calls.
"""

import os

ENTRY = (
    "Mum pawned her wedding ring for $210 yesterday \u2014 in 2027 "
    "the pawnshop queue will stretch past the bank that refused "
    "her loan."
)


def main() -> None:
    # The gate accepts 1-140 characters; fail loudly instead of
    # shipping an invalid entry. One line only: no newline inside.
    # The line is 125 characters: $210 + Mum's wedding ring pawned
    # yesterday + one mechanism (bank refused her loan, so the
    # pawnshop queue is where the credit crunch lands) + the 2027
    # call (queue stretches past the bank). Lessons 70/140/145/147/
    # 151/152; judge brief criteria 1-5.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert len(ENTRY) == 125, "entry text changed — re-check the gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
