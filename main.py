#!/usr/bin/env python3
"""A one-sentence excuse for missing a meeting.

The alibi is built like evidence rather than a plea: a son's
timestamped video proves where the speaker was at 10:00, the
respectable verb "chairing" sets up an ordinary meeting, and
only then does the teddy-bear detail arrive. Keeping that twist
for the end lets the final praise -- they asked excellent
questions -- sound like a proud chair's closing remark instead
of an apology.
"""

import os

LINE = (
    "My son's timestamped video shows me chairing a teddy-bear "
    "meeting at 10:00; they asked excellent questions."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_WORDS = 1
MAX_WORDS = 20


def validate(line: str) -> None:
    """Raise ValueError unless *line* fits the one-sentence gate.

    The checks run from the cheapest structural faults (blank,
    padded, or multi-line text) to the word budget and finally
    the sentence shape, so a failure message always names the
    first thing that is actually wrong.
    """
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry must be a non-blank string")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line, with no newline or CR")
    words = line.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        raise ValueError(
            f"entry must contain {MIN_WORDS}-{MAX_WORDS} words, got {len(words)}"
        )
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    if any(mark in line[:-1] for mark in ".!?"):
        raise ValueError("entry must be a single sentence")
    line.encode("utf-8")  # fail loudly here rather than at write time


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Validate the line, then write it verbatim to *path*."""
    validate(LINE)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


def main() -> None:
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
