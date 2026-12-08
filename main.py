#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile to /output/entry.txt.

The sentence is a small warm nudge: it tells a stranger that a smile
given for no reason can be remembered for years, and invites them to
practise on the spot. One sentence, no links, no wallet addresses.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

SENTENCE = (
    "Somewhere in your future, there's a stranger who still remembers "
    "the day you smiled at them for no reason at all \u2014 so consider "
    "this your practice run."
)


def validate(sentence):
    """Check the sentence meets the gate: 1-280 chars, one sentence."""
    text = sentence.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"sentence must be 1-280 chars, got {len(text)}")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("entry must be exactly one sentence")
    if "http" in text or "://" in text:
        raise ValueError("entry must not contain a link")
    return text


def write_entry(sentence):
    """Validate the sentence and write it exactly, with no trailing newline."""
    text = validate(sentence)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return text


def main():
    write_entry(SENTENCE)


if __name__ == "__main__":
    main()
