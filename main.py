#!/usr/bin/env python3
"""Cutest Dog Picture Showdown — entry program.

Reads the AI-generated cute-dog portrait shipped beside this file
(dog.png) and writes it to $MAKEFUN_OUTPUT_DIR/entry.png, after
validating that it is a whole PNG within the competition gate:
at most 1 MiB (1,048,576 bytes) and at most 1024 x 1024 pixels.

Standard library only — no Pillow, no network. Deterministic:
repeated runs write byte-identical output.
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data):
    """Return (width, height) from a PNG byte string, or None if the
    header is too short or malformed."""
    if len(data) < 33:
        return None
    if data[:8] != PNG_MAGIC:
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "dog.png")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    with open(source_path, "rb") as f:
        data = f.read()

    if data[:8] != PNG_MAGIC:
        print("error: dog.png is not a PNG file", file=sys.stderr)
        return 1

    if len(data) > MAX_BYTES:
        print(
            "error: dog.png is %d bytes, over the %d-byte gate"
            % (len(data), MAX_BYTES),
            file=sys.stderr,
        )
        return 1

    dimensions = png_dimensions(data)
    if dimensions is None:
        print("error: dog.png has a malformed PNG header", file=sys.stderr)
        return 1

    width, height = dimensions
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print(
            "error: dog.png is %dx%d, over the %dx%d gate"
            % (width, height, MAX_DIMENSION, MAX_DIMENSION),
            file=sys.stderr,
        )
        return 1

    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.png")
    with open(output_path, "wb") as f:
        f.write(data)

    # Verify the write landed whole: the gate scorer reads this file,
    # so a short write must fail loudly here, not silently downstream.
    written = os.path.getsize(output_path)
    if written != len(data):
        print(
            "error: wrote %d of %d bytes to %s"
            % (written, len(data), output_path),
            file=sys.stderr,
        )
        return 1

    print(
        "wrote %s (%d bytes, %dx%d)"
        % (output_path, len(data), width, height)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
