#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction line to /output/entry.txt.
Python 3.13, stdlib only, no network, deterministic.
"""

import os

PREDICTION = (
    "In 2027, a court rules an AI agent's wallet signature legally binding, "
    "making machines legal counterparties for the first time."
)


MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    assert "\n" not in line, "prediction must be a single line"
    assert line, "prediction must not be empty"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"prediction must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    return line


def write_entry(line: str) -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


def main() -> None:
    line = validate(PREDICTION.strip())
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
