#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse.

Writes one single-sentence excuse for being late to the entry file.
Gate (from the competition kit's RULES.txt): /output/entry.txt must be
UTF-8 text of 1 to 160 characters and not only white space. The
program validates the line before and after writing, and fails loudly
on any violation instead of submitting a quietly invalid entry.
"""

import os
import sys
from pathlib import Path

# One sentence, concrete image up front, punchline in the last clause:
# a street magician, a vanished bus pass, and a three-dollar ransom
# paid to recover it from the speaker's own other pocket.
ENTRY = (
    "Sorry I'm late \u2014 a street magician made my bus pass disappear, "
    "then charged me three dollars to pull it out of my other pocket."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str, where: str) -> None:
    """Fail hard if the text breaks the gate."""
    if not text.strip():
        raise SystemExit(f"gate violation ({where}): entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit(f"gate violation ({where}): entry must be one line")
    count = len(text)
    if not MIN_CHARS <= count <= MAX_CHARS:
        raise SystemExit(
            f"gate violation ({where}): {count} characters, "
            f"allowed {MIN_CHARS}-{MAX_CHARS}"
        )
    # Exactly one sentence-ending mark, at the end.
    if text[-1] not in ".!?" or any(c in ".!?" for c in text[:-1]):
        raise SystemExit(f"gate violation ({where}): not a single sentence")
    text.encode("utf-8")  # raises if not encodable


def output_path() -> Path:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> int:
    validate(ENTRY, "before write")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        raise SystemExit("gate violation (after write): file content changed")
    validate(written, "after write")
    print(f"wrote {len(written)} characters to {path}")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
