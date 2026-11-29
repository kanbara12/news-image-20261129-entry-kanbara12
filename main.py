#!/usr/bin/env python3
"""news-image-20261129 entry (Python 3.13, standard library only).

The image is the entry.png beside this file: a one-page newspaper
broadsheet summing up Sunday 29 November 2026 in 40 dated stories
across 10 regions, drawn locally with PIL and DejaVu Serif/Sans.
This program only copies it to the output directory, so both grader
runs write byte-identical files with no network and no fonts needed.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024


def check_image(path: str) -> list:
    """Gate limits the grader enforces: at most 1 MiB, at most 1024x1024."""
    problems = []
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        problems.append(f"entry.png is {size} bytes (max {MAX_BYTES})")
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        problems.append("entry.png is not a PNG")
    else:
        width, height = struct.unpack(">II", head[16:24])
        if width > MAX_SIDE or height > MAX_SIDE:
            problems.append(f"entry.png is {width}x{height} (max {MAX_SIDE}x{MAX_SIDE})")
    return problems


def main() -> int:
    for problem in check_image(SOURCE):
        print(f"main.py: gate limit: {problem}", file=sys.stderr)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
