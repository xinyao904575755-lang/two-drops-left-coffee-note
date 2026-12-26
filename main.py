#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

Writes the office-humor note (one line, <=180 chars) to /output/entry.txt.
"""

import os

ENTRY_TEXT = (
    "Congratulations to whoever took the last full cup and left two drops "
    "for the rest of us. A fresh pot takes four minutes. Your legacy takes "
    "longer. Please brew one. Thank you."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the note to *path*, set mode 0644, and return the text."""
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, "entry must be 1-180 chars"
    assert ENTRY_TEXT.strip(), "entry must not be all whitespace"
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    return ENTRY_TEXT


def main() -> None:
    text = write_entry()
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
