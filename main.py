#!/usr/bin/env python3
"""One Word for Monday: a replacement name for the first weekday.

The word is "Primeday": prime (first and best) plus the familiar
-weekday ending, so it reads as a weekday name and drops into any
sentence Monday would fit ("See you on Primeday"). It is built from
its two halves at runtime, checked against the bounty gate (one word,
1-20 characters), and written with no trailing newline to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13, standard library only. Deterministic.
"""

import os
import sys

# The two halves of the replacement weekday name.
FIRST_HALF = "Prime"
SECOND_HALF = "day"

SMALLEST = 1
LARGEST = 20


def build_word():
    """Join the halves into the replacement name."""
    return FIRST_HALF + SECOND_HALF


def problems(candidate):
    """Gate complaints about a candidate word; empty means it passes."""
    complaints = []
    if type(candidate) is not str:
        return ["word is not text"]
    if len(candidate) < SMALLEST or len(candidate) > LARGEST:
        complaints.append(
            "word is %d characters, gate requires %d-%d"
            % (len(candidate), SMALLEST, LARGEST)
        )
    if candidate != candidate.strip():
        complaints.append("word has surrounding whitespace")
    for glyph in candidate:
        if glyph.isspace():
            complaints.append("word contains whitespace; it must be a single word")
            break
    return complaints


def main():
    word = build_word()
    found = problems(word)
    if found:
        print("gate check failed: " + "; ".join(found), file=sys.stderr)
        sys.exit(1)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as sink:
        sink.write(word.encode("utf-8"))
    print("wrote %r (%d chars) to %s" % (word, len(word), path))


if __name__ == "__main__":
    main()
