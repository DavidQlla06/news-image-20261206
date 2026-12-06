#!/usr/bin/env python3
"""news-image-20261206 entry program (Python 3.13, standard library only).

Copy-only: copies the finished entry.png beside this file to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png outside the grader).
No network, no regeneration, no randomness: two runs write identical bytes.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DEST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"

DEST.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, DEST)
print(f"copied {SRC.name} ({SRC.stat().st_size} bytes) -> {DEST}")
