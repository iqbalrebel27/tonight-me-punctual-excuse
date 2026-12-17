#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun entry.

Writes one text message to entry.txt: the excuse fired off to the boss
after waking up two hours late. Under 25 words, at most 180 characters.
The AM/PM alarm mix-up is the confession; yesterday's shirt is the proof.
"""
import os
from pathlib import Path

TEXT = (
    "Sorry, boss—woke two hours late: I set the alarm for 7 p.m., "
    "so tonight-me will be punctual; current-me is sprinting in yesterday's shirt."
)


def main() -> None:
    assert len(TEXT.split()) < 25, len(TEXT.split())
    assert 1 <= len(TEXT) + 1 <= 180, len(TEXT) + 1
    assert "\n" not in TEXT
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    try:
        mirror = Path("output")
        mirror.mkdir(parents=True, exist_ok=True)
        (mirror / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
