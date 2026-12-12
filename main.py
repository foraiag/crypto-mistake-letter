#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake (optimized).

make.fun entry: writes the letter to /output/entry.txt, falling back
to a local output/ directory when /output is not writable.
The letter is 617 characters (cap: 700).
"""
import os

LETTER = """Hey,

Put the phone face-down tonight. I know that sick, hollow refresh — hoping the chart will undo it if you look once more. It won't, and a bad trade is not a verdict on you.

The lesson worth keeping: never make the second decision while you're shaking from the first. No revenge trade, no doubling down to feel even. Sleep, then write what you believed, what happened, and the size that would have let you shrug. That page will protect you longer than this coin could have.

You are still the person I trust. Come by tomorrow; we'll look at it in daylight, eat properly, and talk about anything else first.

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
