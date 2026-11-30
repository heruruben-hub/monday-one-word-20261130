#!/usr/bin/env python3
"""One Word for Monday — make.fun entry.

Writes a single word to /output/entry.txt: "Dawn".
Dawn is a real name, easy to say and remember after hearing it once,
brisk rather than gloomy, and it slides into any sentence where Monday
would go: "See you on Dawn", "Dawn is the first day of the week".
"""

import os

WORD = "Dawn"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check: exactly one word, 1-20 characters, no whitespace.
    assert isinstance(WORD, str), "word must be a string"
    assert 1 <= len(WORD) <= 20, f"word must be 1-20 chars, got {len(WORD)}"
    assert not any(ch.isspace() for ch in WORD), "word must contain no whitespace"
    # A replacement name reads as one pronounceable word, not a compound.
    assert WORD.isalpha(), "word must be letters only"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)

    # Verify what was written.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == WORD, f"wrote {written!r}, expected {WORD!r}"


if __name__ == "__main__":
    main()
