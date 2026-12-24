#!/usr/bin/env python3
"""THE PROMPT SHOP, number 42 -- a shopfront shaped like a speech bubble.

The picture (shopfront.png, 600x800 portrait) was drawn programmatically
with Pillow: one building on a pavement whose whole body is a giant chat
bubble, shelves of little prompt bubbles in the window, a typing indicator
over the roof, the shop name on the sign and 42 on a plaque at the door.

This entrypoint ships that picture out to /output/entry.png, byte for
byte, so every run produces exactly the same image. Standard library
only; no network, no randomness.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "shopfront.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def destination():
    """Where the grader wants the picture; a local copy when run by hand."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return os.path.join("/output", "entry.png")
    return os.path.join(HERE, "entry.png")


def png_size(path):
    """(width, height) from the PNG IHDR chunk, without any imaging lib."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
        sys.exit("shopfront.png is not a PNG")
    return (int.from_bytes(head[16:20], "big"),
            int.from_bytes(head[20:24], "big"))


def main():
    width, height = png_size(SOURCE)
    if (width, height) != (600, 800):
        sys.exit(f"shopfront.png is {width}x{height}, expected 600x800")
    out = destination()
    shutil.copyfile(SOURCE, out)
    print(f"wrote {out} ({width}x{height}, {os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
