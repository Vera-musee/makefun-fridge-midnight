#!/usr/bin/env python3
"""Fridge at midnight: one line entry."""
import os
from pathlib import Path

LINE = 'At midnight the fridge light is the only spotlight where leftover rice gets to audition as a main character.'
LIMIT = 280


def main() -> None:
    assert 0 < len(LINE) <= LIMIT
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    target = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
