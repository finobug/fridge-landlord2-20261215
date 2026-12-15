#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one landlord-style text from the fridge."""

import os
from pathlib import Path

LINE = (
    "3am landlord notice: top-shelf rent is overdue, the leftovers are "
    "squatting since Tuesday, and I'm evicting the expired yogurt at dawn. "
    "Please come settle up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry line must fit the 160-character gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
