#!/usr/bin/env python3
"""Best Excuse Wins — make.fun bounty u-cukimbekk-best-excuse-wins-ff0b70e9.

Writes one short line, the funniest excuse for missing a deadline, to
/output/entry.txt. The output is a fixed string: the program is run twice
and both runs must produce identical output, so there is no randomness,
no network access and nothing read from outside this repository.
"""

import os

EXCUSE = (
    "My toddler renamed the final draft 'poop_final_FINAL2' and deleted "
    "it to make room for a dinosaur game."
)


def main():
    # The gate accepts 1 to 140 characters; fail loudly instead of
    # writing a line the judge would never see.
    if not 1 <= len(EXCUSE) <= 140:
        raise ValueError(f"excuse is {len(EXCUSE)} characters, not 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
