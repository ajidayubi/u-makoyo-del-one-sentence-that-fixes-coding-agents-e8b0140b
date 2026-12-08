#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to /output/entry.txt.

The line targets over-engineering: a coding agent's habit of building
abstractions, config and files nobody asked for. The fix is a stop rule --
ship the smallest diff that makes the test pass, and build nothing the
request never named.
"""

import os
import sys

SENTENCE = (
    "Stop at the smallest diff that makes the test pass \u2014 anything the "
    "request never named (abstraction, config, new file) does not get built."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(sentence):
    """Check the line against the bounty gate before writing it."""
    if not isinstance(sentence, str) or not sentence.strip():
        raise ValueError("sentence must be non-empty text")
    if len(sentence) < MIN_CHARS or len(sentence) > MAX_CHARS:
        raise ValueError(
            "sentence must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(sentence))
        )
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if sentence != sentence.strip():
        raise ValueError("sentence must not have leading/trailing whitespace")
    if "  " in sentence:
        raise ValueError("sentence must not contain double spaces")
    if sentence[-1] not in ".!?":
        raise ValueError("sentence must end with terminal punctuation")


def main():
    validate(SENTENCE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    print("Wrote %d characters to %s" % (len(SENTENCE), out_path))


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        sys.exit(1)
