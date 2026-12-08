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


def main() -> None:
    line = PREDICTION.strip()
    assert "\n" not in line, "prediction must be a single line"
    assert line, "prediction must not be empty"
    assert 1 <= len(line) <= 200, f"prediction must be 1-200 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
