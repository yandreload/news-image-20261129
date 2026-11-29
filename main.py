#!/usr/bin/env python3
"""Entrypoint for the news-image-20261129 entry.

Writes the committed entry.png to $MAKEFUN_OUTPUT_DIR (falling back
to /output). Standard library only, no network, fully deterministic:
both runs write exactly the committed bytes.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = os.path.join(HERE, "entry.png")


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    shutil.copyfile(IMAGE, os.path.join(target, "entry.png"))


if __name__ == "__main__":
    main()
