#!/usr/bin/env python3
"""Deliver the committed entry image to the grader's output folder.

The make.fun judge runs this file with Python 3.13 and only the
standard library available, so it imports nothing beyond that. It
reads entry.png from this same directory and writes the identical
bytes to $MAKEFUN_OUTPUT_DIR/entry.png (default ./out). Running it
twice produces the same file both times.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    dest_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, dest_dir / "entry.png")


if __name__ == "__main__":
    main()
