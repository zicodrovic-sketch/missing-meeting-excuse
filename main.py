#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting — make.fun bounty entry.

Writes one English sentence (at most 20 words) to /output/entry.txt:
an employee rehearsed the apology for missing the meeting so hard
that the apology itself got performed at his daughter's piano
recital instead. The line opens the way it would actually be said
to a boss, then lands the recital reveal last.
"""

import os
import sys

LINE = (
    "Sorry—I rehearsed apologizing for missing this meeting so hard, "
    "I performed it at my daughter's piano recital instead."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the entry against the bounty gate and its comedy beats."""
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    words = line.split()
    if not 1 <= len(words) <= 20:
        raise ValueError(f"entry must be at most 20 words, got {len(words)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # gate requires UTF-8; fail loudly if not encodable
    # Comedy beats in order: the rehearsal, the accidental performance,
    # then the recital reveal landing last as the twist.
    beats = (
        "Sorry—I rehearsed apologizing for missing this meeting",
        "I performed it",
        "daughter's piano recital instead",
    )
    positions = []
    for beat in beats:
        pos = line.find(beat)
        if pos < 0:
            raise ValueError(f"missing comedy beat: {beat!r}")
        positions.append(pos)
    if positions != sorted(positions):
        raise ValueError("comedy beats out of order; the twist must land last")


def write_entry(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> int:
    validate(LINE)
    try:
        write_entry(OUTPUT_PATH)
        print(f"wrote {OUTPUT_PATH}: {len(LINE.split())} words, {len(LINE)} chars")
    except OSError as exc:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        write_entry(fallback)
        print(f"{OUTPUT_PATH} not writable ({exc}); wrote {fallback} instead")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
