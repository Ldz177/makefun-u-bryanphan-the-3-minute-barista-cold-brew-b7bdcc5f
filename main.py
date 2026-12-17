#!/usr/bin/env python3
"""Write the cold brew concentrate recipe to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "90g coarse coffee (sea-salt grind) +450g cold filtered water, 1:5. "
    "Stir 10s, no dry pockets; cover, fridge 18h. "
    "Paper-filter, leave last 30g sludge. Dilute 1 part +1.5 parts water."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip()
    # ENTRY_OUTPUT only overrides the path for local testing; the sealed
    # scorer runs with no override and reads the default /output/entry.txt.
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
