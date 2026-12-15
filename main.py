#!/usr/bin/env python3
"""The text a fridge sends its owner at 3AM, in one line.

Dry, needy, and observant: the fridge keeps the receipts on every
midnight visit, and tonight the receipt is shredded cheese eaten
straight from the bag, over the sink, after a sworn "just water."
"""

import os
import sys

TEXT = (
    "3:12 AM — you said 'just water,' then ate shredded cheese "
    "straight from the bag over the sink like a raccoon with a "
    "mortgage. I saw. I'm always on."
)


def main():
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 160, len(line)
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
    sys.exit(0)
