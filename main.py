#!/usr/bin/python3
"""Build the front page picture for 4 December 2026 and save it.

Everything here uses only the Python standard library, and nothing
in the pipeline touches the network, the clock, or any random source,
so running this twice produces exactly the same file both times.
All of the actual drawing lives in the sibling module draw.py; the
job of this file is to pick where the finished picture goes, ask
draw.py to paint it, store the bytes, and double-check what landed
on disk before reporting back.

The destination folder is made when it does not exist yet. This
script never removes a folder, and it never clears one out either.
"""

import os, sys
from hashlib import sha256
from struct import unpack_from

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

import draw  # noqa: E402  -- sibling module, loaded after the path fix above

_PICTURE_NAME = "entry.png"
_BYTE_LIMIT = 1024 * 1024
_PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
_IHDR_TAG = b"IHDR"


def pick_destination():
    """Decide the folder for entry.png, honouring the grader first."""
    wanted = os.getenv("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return wanted
    shared = "/output"
    if os.path.isdir(shared):
        return shared
    return os.path.join(_SCRIPT_DIR, "out")


def inspect_header(picture_path):
    """Pull width, height, depth and colour type out of a PNG head."""
    with open(picture_path, "rb") as handle:
        opening = handle.read(33)
    if opening[:8] != _PNG_MAGIC:
        raise ValueError("file does not start with a PNG signature")
    if opening[12:16] != _IHDR_TAG:
        raise ValueError("first PNG chunk is not IHDR")
    wide, tall = unpack_from(">II", opening, 16)
    return wide, tall, opening[24], opening[25]


def run():
    """Render the page, write entry.png, verify it, and print a summary."""
    target = pick_destination()
    os.makedirs(target, exist_ok=True)
    picture_path = os.path.join(target, _PICTURE_NAME)
    page = draw.render()
    blob = draw.encode_png(page)
    with open(picture_path, "wb") as handle:
        handle.write(blob)
    wide, tall, depth, kind = inspect_header(picture_path)
    if (wide, tall) != (draw.W, draw.H):
        raise ValueError(
            "rendered at %d by %d, expected %d by %d"
            % (wide, tall, draw.W, draw.H)
        )
    if len(blob) > _BYTE_LIMIT:
        raise ValueError(
            "entry.png is %d bytes, over the 1 MiB cap" % len(blob)
        )
    fingerprint = sha256(blob).hexdigest()
    print(f"wrote {picture_path}")
    print(f"size: {len(blob)} bytes")
    print(f"dimensions: {wide}x{tall}, bit depth {depth}, colour type {kind}")
    print(f"stories: {len(draw.STORIES)}, regions: {len(draw.region_counts())}")
    print(f"sha256: {fingerprint}")


_RUN_AS_SCRIPT = __name__ == "__main__"
if _RUN_AS_SCRIPT:
    sys.exit(run())
