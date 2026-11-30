#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "The Friday Afternoon Alibi": Deadpan reframe with Friday-specific timing: the agent rebrands the outage as an early weekend and doubles down with 'never looked this relaxed'; tighter and fresher than the backup-folder and promoted-bug lines.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "I didn't break production - I gave it an early weekend, and honestly, it's never looked this relaxed."
TEXT = LINE + "\n"
MAX_CHARS = 160


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
