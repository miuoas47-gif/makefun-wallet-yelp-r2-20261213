#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Prints a single-line Yelp-style review written from the wallet's
point of view and writes the same line, with a trailing newline,
to entry.txt in $MAKEFUN_OUTPUT_DIR (or the current directory when
that variable is unset).
"""

import os
import sys
from pathlib import Path

# The whole entry: one vivid habit, dry understatement, a twist.
# Revision: dropped to one star and swapped the generic sale for a
# specific, damning purchase, ending on the wallet's transfer plea.
REVIEW = (
    "★☆☆☆☆ Opened at payday, empty by midnight on 'essential' snacks "
    "and a case for a phone he doesn't own yet. I am a wallet, not a "
    "magic trick — please transfer me."
)

MAX_CHARS = 200


def validate(review: str) -> str:
    """Return the review unchanged, or raise ValueError if invalid."""
    if not review.strip():
        raise ValueError("review must not be empty")
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")
    if len(review) > MAX_CHARS:
        raise ValueError(
            f"review is {len(review)} chars; limit is {MAX_CHARS}"
        )
    if review != review.strip():
        raise ValueError("review must not have surrounding whitespace")
    stars = sum(review.count(glyph) for glyph in ("★", "☆"))
    if stars != 5:
        raise ValueError(f"review must show a 5-star rating, found {stars}")
    return review


def main() -> int:
    review = validate(REVIEW)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(review + "\n", encoding="utf-8")
    print(review)
    return 0


if __name__ == "__main__":
    sys.exit(main())
