#!/usr/bin/env python3
"""Emit the Friday Afternoon Alibi entry line to entry.txt."""
import os
from pathlib import Path

ALIBI = "I didn't break production - I gave it an early weekend, and honestly, it's never looked this relaxed."
LIMIT = 160


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def check_alibi(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("alibi must not be blank")
    if len(cleaned) > LIMIT or "\n" in cleaned:
        raise ValueError("alibi must fit on one line within the limit")
    return cleaned


def main() -> None:
    line = check_alibi(ALIBI)
    destination().write_bytes((line + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
