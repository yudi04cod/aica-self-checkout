#!/usr/bin/env python3
"""The Self-Checkout Is Judging You — one funny line from a smug till.

The program writes a single line (1-200 characters) to /output/entry.txt:
a judgmental self-checkout machine passing verdict on a shopper whose
entire basket is twelve yoghurts and nothing else.
Standard library only, fully deterministic.
"""

import os

LINE = (
    "Twelve yoghurts and nothing else. At this point I'm less a "
    "checkout, more a witness to your life choices."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-200")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
