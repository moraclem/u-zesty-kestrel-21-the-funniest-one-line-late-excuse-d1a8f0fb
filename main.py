#!/usr/bin/env python3
"""Write one single-sentence late excuse to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — the man ahead of me paid for his coffee "
    "in exact change, with a story for every coin."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(EXCUSE) <= 160:
        raise ValueError("excuse must be between 1 and 160 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
