#!/usr/bin/env python3
"""Entry for the make.fun bounty "Funniest Error Message for Real Life Wins".

Writes one single-sentence error message to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

ENTRY = (
    "Error 503: Sleep is unavailable at 3am while the brain "
    "replays one awkward comment from 2014."
)


def check_entry(text):
    """Fail loudly if the entry would break the bounty gate."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-180")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry is {len(words)} words, limit is 25")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
