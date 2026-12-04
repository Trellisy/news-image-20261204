#!/usr/bin/env python3
"""Ship the finished one-day world overview for Friday 4 December 2026.

The artwork itself lives beside this file as entry.png: a single
1024x1024 picture that gathers the day's reporting from around the
planet -- the mourning in Kyiv, the Reserve Bank of India's half-point
move, mines in the sea lanes off Oman, a night train carrying Kim Jong
Un home, the deadly unrest in Papua, a shortened sentence for Yoon in
Seoul, a country-wide stoppage in Italy, record heat and fire bans
around Sydney, troops assembling for Gaza, a sentencing in Maryland,
a vice-president testifying in Manila, a quiet Gambia on the eve of
its vote, and forty nations talking shadow fleets in Paris. Thirty-nine
stories from eleven regions sit alongside thirteen hand-drawn scene
cards, a pinned world map, an hour-by-hour timeline, a strip of the
day's big numbers, two dozen further one-line items, a note on how
firm each report is, and a bar that names the previous day's stories
deliberately left out.

This program does not draw anything. The picture was already drawn,
checked by eye, and frozen; this file only carries it to the place
the grader looks, /output/entry.png (or wherever the
MAKEFUN_OUTPUT_DIR variable points), and proves the copy arrived
intact. Nothing here reaches the network, nothing depends on a
third-party package, and the same input always yields the same
output bytes.
"""

from __future__ import annotations

import os
import struct
import sys
from hashlib import sha256
from pathlib import Path
from shutil import copyfile

# The picture this entry is judged on, kept next to this script.
SOURCE_NAME = "entry.png"

# Caps from the competition rules: one mebibyte, and no side longer
# than a thousand and twenty-four pixels.
MAX_FILE_BYTES = 1_048_576
MAX_SIDE_PIXELS = 1024

# The eight bytes every PNG file starts with.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def picture_path() -> Path:
    """Where the frozen picture lives in this repository."""
    return Path(__file__).resolve().parent / SOURCE_NAME


def png_dimensions(path: Path) -> tuple[int, int]:
    """Pull width and height out of the PNG's IHDR chunk.

    The first eight bytes are the signature, the next four give the
    IHDR length, the next four spell IHDR, and then come width and
    height as two big-endian unsigned words.
    """
    with path.open("rb") as handle:
        header = handle.read(24)
    if header[:8] != PNG_MAGIC:
        raise ValueError(f"{path.name} does not start with a PNG signature")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def fingerprint(path: Path) -> str:
    """The SHA-256 hex digest of a file, read in modest chunks."""
    digest = sha256()
    with path.open("rb") as handle:
        while True:
            chunk = handle.read(1 << 16)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def rule_warnings(path: Path) -> list[str]:
    """Flag any breach of the picture caps; a breach only warns.

    A warning never stops the run: the grader applies the caps
    itself, and this check is here so a too-large picture is
    noticed in the log instead of slipping through silently.
    """
    problems: list[str] = []
    nbytes = path.stat().st_size
    if nbytes > MAX_FILE_BYTES:
        problems.append(
            f"picture over cap: {nbytes:,} bytes, limit {MAX_FILE_BYTES:,}"
        )
    width, height = png_dimensions(path)
    if width > MAX_SIDE_PIXELS or height > MAX_SIDE_PIXELS:
        problems.append(
            f"picture over size: {width}x{height}, "
            f"limit {MAX_SIDE_PIXELS}x{MAX_SIDE_PIXELS}"
        )
    return problems


def output_directory() -> Path:
    """The folder the picture goes to, overridable for local runs."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def deliver() -> int:
    """Copy the picture out and confirm the copy byte for byte.

    The copy is a plain file copy, so running this twice -- as the
    grader does -- writes identical bytes both times.
    """
    source = picture_path()
    for problem in rule_warnings(source):
        print(problem, file=sys.stderr)

    destination_dir = output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / SOURCE_NAME
    copyfile(source, destination)

    source_hash = fingerprint(source)
    copy_hash = fingerprint(destination)
    if source_hash != copy_hash:
        print("copy mismatch: output differs from source", file=sys.stderr)
        return 1

    size = destination.stat().st_size
    print(f"wrote {destination} ({size} bytes, sha256 {copy_hash[:16]}...)")
    return 0


def main() -> int:
    return deliver()


if __name__ == "__main__":
    sys.exit(main())
