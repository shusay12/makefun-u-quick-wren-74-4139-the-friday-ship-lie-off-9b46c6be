#!/usr/bin/env python3
"""The Friday Ship Lie-Off -- make.fun entry.

Writes one line (<=140 characters) to /output/entry.txt: the most
convincing lie a developer tells themselves right before shipping
on a Friday.

Standard library only. Fully deterministic: the line is a constant,
so every run produces byte-identical output.
"""

import os

ENTRY = (
    "I'll merge it Friday \u2014 if it breaks, nobody's watching until "
    "Monday, and a bug nobody sees is basically a feature in witness "
    "protection."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> None:
    """Check the entry against the bounty gates before writing it."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, outside the 1-%d gate" % (len(text), MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("entry is blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    if any(ord(ch) < 0x20 for ch in text):
        raise SystemExit("entry must not contain control characters")


def main() -> None:
    validate_entry(ENTRY)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back what was written and confirm it matches byte for byte,
    # so a truncated or mangled write can never pass silently.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("read-back mismatch: entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
