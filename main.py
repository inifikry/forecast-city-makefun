#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't.

Writes one line, the funniest weather forecast for the fictional
city of Snarlwick, to /output/entry.txt.
"""

import os

FORECAST = (
    "In Snarlwick, light rain falls upward today. "
    "Umbrellas optional, hats mandatory, gravity under review."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = FORECAST.strip()
    assert 1 <= len(line) <= 120, f"forecast is {len(line)} characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
