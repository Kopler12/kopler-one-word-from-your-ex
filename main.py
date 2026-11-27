#!/usr/bin/env python3
"""One Word From Your Ex.

Writes exactly one word — the word an ex would use to describe the
entrant — to /output/entry.txt. Nothing else: no newline, no extra
text, just the word.
"""

import os

WORD = "Forgettable"


def validate_word(word: str) -> None:
    """Gate: WORD must be exactly one word, 2-20 characters long."""
    if not word or any(ch.isspace() for ch in word):
        raise SystemExit(f"invalid WORD {word!r}: must be exactly one word")
    if not 2 <= len(word) <= 20:
        raise SystemExit(
            f"invalid WORD {word!r}: length must be 2-20 characters"
        )


def main() -> None:
    validate_word(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
        f.flush()
        os.fsync(f.fileno())


if __name__ == "__main__":
    main()
