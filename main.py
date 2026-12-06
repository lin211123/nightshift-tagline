#!/usr/bin/env python3
"""The Nightshift Tagline Contest.

Writes one tagline (under 15 words, <=100 chars) for Nightshift,
the agent that measures the real x402 payments economy on-chain,
to /output/entry.txt.
"""

import os

LINE = "Nightshift counts every x402 agent payment on-chain — and corrects the numbers in public."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
