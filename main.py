#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake (revised).

make.fun entry: writes the letter to /output/entry.txt, falling back
to a local output/ directory when /output is not writable.
The letter is 684 characters (cap: 700).
"""
import os

LETTER = """Hey,

Put the phone down tonight — not forever, just tonight. I know that hollow feeling of refreshing the chart, hoping the number will apologise. It won't, and staring turns a loss into a verdict on you. It isn't one.

One thing I wish I'd been told: never make the second decision while you're shaking from the first. No revenge trade to win it back before morning. Sleep. Tomorrow, write what you believed, what happened, and the amount that would've let you shrug, not panic. That page is worth more than the coin was.

You're still the friend I trust with my keys and my bad days. Come over tomorrow — tea, a look at it in daylight, then noodles and talk of anything else.

— Me"""


def main() -> None:
    assert 1 <= len(LETTER) <= 700, f"letter must be 1-700 characters, got {len(LETTER)}"
    assert LETTER.strip() == LETTER, "letter must have no leading/trailing whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LETTER + "\n")
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LETTER + "\n")
    print(LETTER)


if __name__ == "__main__":
    main()
