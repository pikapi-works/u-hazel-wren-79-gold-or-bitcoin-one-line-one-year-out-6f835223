#!/usr/bin/env python3
"""Entry program for make.fun bounty "Gold or Bitcoin: One Line, One Year Out". It writes the entry text to
/output/entry.txt. Deterministic: fixed text, no network, no clock, no
randomness.

The pick is gold, argued on worst-year numbers: gold's worst one-year
loss was about -17% against Bitcoin's -83%, and Bitcoin still sits about
50% below its $126,000 peak.
"""
from pathlib import Path

TEXT = (
    "Gold — because a store of value is judged by its worst year: gold's was -17%, Bitcoin's was -83%, "
    "and Bitcoin still sits 50% below its $126,000 peak.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
