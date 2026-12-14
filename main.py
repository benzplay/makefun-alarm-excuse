#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You — a make.fun entry.

The alarm clock explains itself, in its own voice.

It did ring. What happened next was a pillow, an accusation,
and a promotion it never applied for. Standard library only.
"""

import os

LINE = 'I rang at seven; you called me a liar, threw a pillow, and promoted the snooze button to manager.'

LIMIT = 200


def checked(text):
    """Keep the line inside the gate: one line, 1-200 characters."""
    if text.strip() != text or not text:
        raise ValueError("the line needs no padding and no emptiness")
    if "\n" in text or "\r" in text:
        raise ValueError("a one-liner stays on one line")
    if len(text) > LIMIT:
        raise ValueError(f"the gate stops at {LIMIT} characters")
    return text


def main():
    line = checked(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{line}  [{len(line)} chars, {len(line.split())} words]")


if __name__ == "__main__":
    main()
