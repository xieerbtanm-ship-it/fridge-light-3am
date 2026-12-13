#!/usr/bin/env python3
"""Write the fridge-light entry line to /output/entry.txt.

The gate expects UTF-8 text of 1-160 characters in /output/entry.txt.
This program validates the line, writes it byte-for-byte with no
trailing newline, then reads it back to prove the file is exact.
"""

import sys
from pathlib import Path

ENTRY = (
    'Two cold turkey slices, 3:30 a.m. Alex whispers, '
    '"Protein for tomorrow\'s workout." '
    "Breakfast blames the goldfish, who has no arms and no alibi."
)
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 160


def validate(text: str) -> bytes:
    """Return the UTF-8 payload, raising ValueError on any gate breach."""
    if not text.strip():
        raise ValueError("entry is blank")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    bad = [ch for ch in text if ord(ch) < 32 or ord(ch) == 127]
    if bad:
        raise ValueError(f"entry contains control character(s): {bad!r}")
    return text.encode("utf-8")


def main() -> int:
    try:
        payload = validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(payload)  # exact bytes, no trailing newline

    read_back = OUTPUT_PATH.read_bytes()
    if read_back != payload:
        print("verification failed: /output/entry.txt differs from entry", file=sys.stderr)
        return 1

    print(read_back.decode("utf-8"))
    print(f"characters: {len(ENTRY)} ({len(payload)} UTF-8 bytes) -> {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
