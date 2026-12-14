#!/usr/bin/env python3
"""The alarm clock defends itself, in first person, in one line."""

import os
import sys

DEFENSE = (
    "I rang at seven; you called me a liar, threw a pillow, and "
    "promoted the snooze button to manager."
)
LIMIT = 200


def check(sentence):
    if sentence.strip() != sentence or not sentence:
        sys.exit("the defense must arrive unpadded and non-empty")
    if "\n" in sentence:
        sys.exit("one line only, the pillow saw to that")
    if len(sentence) > LIMIT:
        sys.exit("over the 200 character gate")
    return sentence


def main():
    sentence = check(DEFENSE)
    dest = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(dest, exist_ok=True)
    path = os.path.join(dest, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    print(sentence)
    print(len(sentence), "chars,", len(sentence.split()), "words, zero apologies owed")


if __name__ == "__main__":
    main()
