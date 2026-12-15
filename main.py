#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late (make.fun entry).

Writes a single short excuse to entry.txt in the output directory.
The gate: UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

# The line: a believable core (ready early, sat down, lost track of
# time) with one dry twist, plus an ETA like a real text would have.
EXCUSE = (
    "Sorry I'm late — I was ready early, sat down for 'one minute' "
    "to celebrate, and the couch filed for custody. 10 minutes away."
)


def validate(text: str) -> str:
    """Check the line against the gate before anything is written.

    The sealed scorer accepts UTF-8 text of 1 to 140 characters that
    is not only white space. The brief also wants one short line a
    real person would send, so reject embedded newlines too. The
    trailing newline added on write keeps the file at 126 characters,
    still inside the cap however the scorer counts it.
    """
    if not 1 <= len(text) <= 140:
        raise ValueError(f"excuse is {len(text)} chars, gate allows 1-140")
    if not text.strip():
        raise ValueError("excuse is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    return text


def output_path() -> str:
    """Return where entry.txt goes: $OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(validate(EXCUSE) + "\n")
    print(f"wrote {len(EXCUSE)} chars to {path}")


if __name__ == "__main__":
    main()
