#!/usr/bin/env python3
"""Entrypoint: render the 4 December 2026 world-news front page.

Standard library only. No network, no clock, no randomness: two runs
write byte-identical PNGs. The picture is drawn by draw.py (embedded
5x7 bitmap font, deterministic PNG encoder); this file only wires the
output directory, runs the render, and verifies the result.

The output directory is created if missing; it is never deleted.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import draw


def output_dir():
    """Grader contract: MAKEFUN_OUTPUT_DIR, else /output, else ./out."""
    d = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if d:
        return d
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(HERE, "out")


def png_info(path):
    """Read PNG header fields without any image library."""
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR first")
    width, height, depth, ctype = struct.unpack(">IIBB", head[16:26])
    return width, height, depth, ctype


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    canvas = draw.render()
    data = draw.encode_png(canvas)
    with open(out_path, "wb") as f:
        f.write(data)
    width, height, depth, ctype = png_info(out_path)
    if (width, height) != (draw.W, draw.H):
        raise ValueError("unexpected size %dx%d" % (width, height))
    if len(data) > 1048576:
        raise ValueError("entry.png over 1 MiB: %d bytes" % len(data))
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s" % out_path)
    print("size: %d bytes" % len(data))
    print("dimensions: %dx%d, bit depth %d, colour type %d"
          % (width, height, depth, ctype))
    print("stories: %d, regions: %d" % (len(draw.STORIES),
                                        len(draw.region_counts())))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
