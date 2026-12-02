#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one original, funny one-line excuse for missing the morning
standup to /output/entry.txt, per the kit's program/v1 harness.
"""

from pathlib import Path

ENTRY = (
    "Sorry I missed standup \u2014 my dog figured out the front door this morning, "
    "so I spent the whole meeting chasing him down the street in my socks."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
