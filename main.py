#!/usr/bin/env python3
"""One Word Monday: my Monday in exactly one word.

The word is Autopilot. A Monday morning runs on autopilot — still
half asleep, the brain not switched on yet, the body going through
the motions on muscle memory (alarm, shower, keys, desk) while the
week gets going without waiting for me to catch up. Everyone knows
that feeling the moment they hear it. Nine letters, one word, and
nothing else to explain.

Running this program writes that word, and only that word, to the
file entry.txt inside the directory named by the MAKEFUN_OUTPUT_DIR
environment variable. There is no trailing newline. Before writing,
the word is checked against the contest gate; after writing, the
file is read back and its bytes are compared with what was meant
to be written.
"""

import os
import sys

ENTRY_WORD = "Autopilot"
OUTPUT_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 16


def check_word(word):
    """Return an error message if word breaks the gate, else None."""
    if not word:
        return "the entry word is empty"
    if word != word.strip():
        return "the entry word has leading or trailing whitespace"
    if len(word) < MIN_CHARS or len(word) > MAX_CHARS:
        return "the entry word must be %d-%d characters, got %d" % (
            MIN_CHARS,
            MAX_CHARS,
            len(word),
        )
    if word.count(" ") or word.count("\t"):
        return "the entry must be a single word"
    if "\n" in word or "\r" in word:
        return "the entry must be a single line"
    if len(word.split()) != 1:
        return "the entry must be exactly one word"
    return None


def main():
    problem = check_word(ENTRY_WORD)
    if problem is not None:
        print("error: " + problem, file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    data = ENTRY_WORD.encode("utf-8")
    target = os.path.join(output_dir, OUTPUT_NAME)
    os.makedirs(output_dir, exist_ok=True)
    with open(target, "wb") as out:
        out.write(data)

    with open(target, "rb") as handle:
        stored = handle.read()
    if stored != data:
        print("error: the bytes on disk do not match the word", file=sys.stderr)
        return 1
    if os.path.getsize(target) != len(data):
        print("error: the file on disk has the wrong size", file=sys.stderr)
        return 1

    text = stored.decode("utf-8")
    if text != ENTRY_WORD or len(text) > MAX_CHARS or "\n" in text:
        print("error: the output on disk fails the gate", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
