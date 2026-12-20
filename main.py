#!/usr/bin/env python3
"""Snooze-button review blurb, written for the alarm-clock bounty.

The joke is a headcount: three sleepers woken at 4:47, one reviewer
still asleep. The program only has to deliver that one line intact.
"""
import os
from pathlib import Path

# Headcount first, reviewer last: that ordering is the whole review.
REVIEW = (
    "Two stars: at 4:47 it woke my wife, the baby, and the "
    "neighbor's rooster \u2014 everyone except me."
)
CAP = 140          # bounty character cap
GATE = 110         # stricter house one-liner gate, in bytes


def check(text):
    if "\n" in text or not text.strip():
        raise SystemExit("review must be exactly one non-empty line")
    if len(text) > CAP:
        raise SystemExit(f"review is {len(text)} chars, cap is {CAP}")
    if len(text.encode("utf-8")) > GATE:
        raise SystemExit("review exceeds the 110-byte gate")


def output_dir():
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        return Path(named)
    server = Path("/output")
    return server if server.is_dir() else Path("output")


def main():
    check(REVIEW)
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    # Echo it so a half-awake reviewer can read the verdict in the log.
    print(REVIEW)


if __name__ == "__main__":
    main()
