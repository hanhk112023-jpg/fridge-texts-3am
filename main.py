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

# Drafts the fridge rejected before sending, and why they lost:
REJECTED = (
    # Too vague: no evidence, no receipt, could be any kitchen.
    "It's 3AM and you're back again. We need to talk about us.",
    # Funny, but the pasta is doing all the work and the fridge
    # sounds like a bystander instead of the wounded party.
    "The leftover pasta has seen you three times tonight. Commit.",
    # The stare is relatable; the nine-minute return is the joke,
    # yet it never names what was actually eaten in the dark.
    "You stared at the leftovers like they owed you money. "
    "We both know you'll be back in nine minutes.",
)

# The winner keeps three things the drafts each dropped: a timestamp
# that feels like a text thread, one concrete midnight food crime,
# and a closing line only an appliance that never sleeps can deliver.
WHY_IT_WINS = (
    "timestamp, evidence, and the quiet threat of being always on"
)


def main():
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 160, len(line)
    assert line not in REJECTED and WHY_IT_WINS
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
