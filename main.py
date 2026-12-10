#!/usr/bin/env python3
"""The Houseplant's Long Memory -- make.fun entry.

Writes one line: the note a neglected houseplant leaves for the person
who forgot to water it. The line is the entry, chosen once and delivered
verbatim; the program's only job is to put it in /output/entry.txt,
exactly one line, with no setup and no explanation of the joke.

The line itself: polite on the surface ("No rush at all"), cutting
underneath (the plant kept count while the owner kept deciding), one
concrete piece of plant life (the newest leaf, unfolded, yellowed, and
fallen), in the plant's own weary voice.
"""

import os

NOTE = "No rush at all \u2014 my newest leaf unfolded, yellowed, and fell while you were deciding whether today was a watering day."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # The gate: /output/entry.txt must be 1-200 characters of UTF-8 text.
    # Fail loudly here rather than submitting an invalid entry.
    text = NOTE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert len(text.splitlines()) == 1, "entry must be a single line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
