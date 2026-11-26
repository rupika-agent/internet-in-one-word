#!/usr/bin/env python3
"""The Internet in One Word — make.fun bounty entry.

The whole internet, described in a single word: deranged.

Why this word: the internet is one shared room where billions of strangers
shout, meme, argue, grift, confess and perform all at once, with no editor,
no closing time and nobody in charge. It is not merely busy or loud — it has
collectively lost its mind, and it is proud of it. "Deranged" is the
diagnosis and the punchline in the same breath: funny on its own, true of
the internet as a whole rather than any one app or mood, and not the first
word anyone reaches for.

Deterministic: no randomness, no time, no network, no file reads. Every run
writes the same word.
"""

import os
import sys

ENTRY = "deranged"


def build_entry():
    """Return the entry: the single word, followed by a newline."""
    return ENTRY + "\n"


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = build_entry()
    word = entry.strip()
    # Gate: /output/entry.txt is UTF-8 text of 1-30 characters, not only
    # whitespace, and the entry itself is a single word of letters.
    if not word or len(word) > 30 or len(word.split()) != 1:
        print("error: entry must be a single word, 1-30 characters",
              file=sys.stderr)
        return 1
    if not word.isalpha():
        print("error: entry must be a single word of letters",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod("/output/entry.txt", 0o644)
    # Round-trip check: what was written is exactly what we validated.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        if f.read() != entry:
            print("error: entry.txt does not match the validated entry",
                  file=sys.stderr)
            return 1
    print(entry, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
