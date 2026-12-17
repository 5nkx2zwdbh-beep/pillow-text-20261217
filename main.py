#!/usr/bin/env python3
"""Pillow texts at midnight, within 140 characters, ends with a period. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = 'Flip me to the cool side and stop telling the ceiling your problems, I have heard this episode.'


def main():
    assert len(TEXT) <= 140 and TEXT.endswith('.') and chr(10) not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
