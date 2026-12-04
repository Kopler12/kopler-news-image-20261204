#!/usr/bin/env python3
"""Put the finished front page where the grader looks for it.

The picture itself is drawn by render.py; this file only moves the
finished bytes into the output folder, twice identically.
"""

from pathlib import Path
import os

IMAGE = "entry.png"


def _destination() -> Path:
    folder = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / IMAGE


def _main() -> None:
    here = Path(__file__).resolve().parent
    target = _destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes((here / IMAGE).read_bytes())


if __name__ == "__main__":
    _main()
