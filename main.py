#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one line - the funniest one-line hotel review a cat would leave
for its human - to /output/entry.txt. Pure standard library.
"""

import os

REVIEW = (
    "Five stars: heated bed, a chef who apologises to the food bowl, "
    "and a concierge who knocks before entering my sunbeam."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 159, f"entry must be 1-159 chars, got {len(text)}"
    assert text.strip() == text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
