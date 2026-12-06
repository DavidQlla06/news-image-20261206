#!/usr/bin/env python3
"""Copy-only entry program for news-image-20261206.

Copies the pre-rendered entry.png into /output/entry.png.
No regeneration, no network, deterministic: two runs write identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)


if __name__ == "__main__":
    main()
