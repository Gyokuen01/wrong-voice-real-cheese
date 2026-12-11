#!/usr/bin/env python3
"""Write one dog's Yelp-style review of living with its owner.

The joke is a household habit seen from the floor: the owner performs
the dog's inner voice in baby talk whenever the dog looks at the
fridge, and in that borrowed voice the dog only ever begs for cheese.
The complaint is the voice; the reason to stay is that the cheese
nevertheless arrives. Rating first, verdict last, one line total.
"""

import os
from pathlib import Path

REVIEW = (
    "4/5: He does my voice in baby talk whenever I stare at the fridge, "
    "and somehow I only ever beg for cheese. Wrong voice. Real cheese. "
    "Would live here again."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
