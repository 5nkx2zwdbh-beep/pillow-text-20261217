#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight.

Brief: one short funny line, the message a pillow would send
the person sleeping on it, within 140 characters, finishing
with a period. Pillow voice, punchline timing, fresh idea.
Hand-written 2026-12-17; length verified locally (95 chars).
"""
import os
from pathlib import Path

TEXT = (
    "Flip me to the cool side and stop telling the ceiling "
    "your problems, I have heard this episode."
)


def main():
    assert len(TEXT) <= 140, len(TEXT)
    assert TEXT.endswith(".")
    assert "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # cool side, please


if __name__ == "__main__":
    main()
