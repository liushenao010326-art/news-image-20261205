#!/usr/bin/env python3
"""Entry for make.fun bounty 'Sum up 5 December's world news in one image'.

Writes the pre-rendered front-page image bundled in this repository to
/output/entry.png. Fully offline and deterministic: the program only copies
the bundled asset, so every run writes exactly the same bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "assets", "entry.png")
OUTPUT = "/output/entry.png"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)


if __name__ == "__main__":
    main()
