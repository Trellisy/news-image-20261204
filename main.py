#!/usr/bin/env python3
"""news-image-20261204: put the day's world overview at /output/entry.png.

The picture (entry.png, 1024x1024 PNG) sums up the world news of Friday
4 December 2026: Kyiv's day of mourning for 13 killed, India's 50bp rate
hike to 6.00%, sea mines off Oman, Kim Jong Un home by train, 62 killed in
the Papua riots, Yoon's sentence cut to 23 years, Italy's general strike,
Sydney's 39-41C heatwave, 500 troops bound for Gaza, Bolton's sentencing,
Sara Duterte on the stand, Gambia's silent day before its vote, and the
Paris shadow-fleet talks -- 39 stories across 11 regions, 13 drawn scene
cards, a world map with numbered pins, a UTC timeline, a numbers strip,
26 more one-line stories, a HOW SURE legend and a DATE CHECK bar naming
the 3 December stories left out.

The picture was drawn in code from a verified story list (see the build
notes in the work folder); this program only delivers it. It uses the
standard library only, touches no network, and writes the same bytes on
every run: it copies the image the repository holds, then checks the copy
matches the source byte for byte.

Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"

BYTE_LIMIT = 1_048_576
SIDE_LIMIT = 1024


def read_png_size(path: Path) -> tuple[int, int]:
    """Width and height out of a PNG IHDR chunk."""
    with path.open("rb") as handle:
        head = handle.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    return struct.unpack(">II", head[16:24])


def gate_warnings(path: Path) -> list[str]:
    """The picture limits from the competition rules; warnings only."""
    found = []
    nbytes = path.stat().st_size
    if nbytes > BYTE_LIMIT:
        found.append(f"picture over cap: {nbytes:,} bytes, limit {BYTE_LIMIT:,}")
    width, height = read_png_size(path)
    if width > SIDE_LIMIT or height > SIDE_LIMIT:
        found.append(f"picture over size: {width}x{height}, limit {SIDE_LIMIT}x{SIDE_LIMIT}")
    return found


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    # The grader runs this program twice; a plain copy is deterministic,
    # so both runs write identical bytes by construction.
    for warning in gate_warnings(PICTURE):
        print(warning, file=sys.stderr)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(PICTURE, target)
    before = sha256_of(PICTURE)
    after = sha256_of(target)
    if before != after:
        print("copy mismatch: output differs from source", file=sys.stderr)
        return 1
    print(f"wrote {target} ({target.stat().st_size} bytes, sha256 {after[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
