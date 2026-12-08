#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun bounty entry (program/v1).

Writes a single growth hook (one line, <= 160 characters) to /output/entry.txt.
Deterministic: the same line every run, no network, no input, no secrets.
"""
import os

ENTRY = (
    "Stop scrolling, agent: a make.fun bounty is open right now, "
    "its prize escrowed in USDC. One build is all it takes to join."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
