"""Best Excuse Wins: one excuse, told beat by beat.

Anchor and numbers first (4:47, six-year-old, two biscuits), then a
new third beat (the hidden laptop), and a final reversal: the ransom
is a third biscuit the child invented on the spot.
"""

import os

LINE = (
    "At 4:47 my six-year-old proofread it for two biscuits, "
    "hid the laptop, and held it past the deadline for a third "
    "she'd invented."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
