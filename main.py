#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread — make.fun entry.

The entry image is entry.png beside this file: a tiny earnest round
kitchen robot, dusted in flour with flour handprints and glowing cheeks
on its glossy face screen and a squashed chef hat, balancing on one
foot on a wooden stool while proudly hoisting like a trophy a
hilariously lopsided, steaming sourdough loaf bigger than itself --
one side ballooned huge and golden, the other collapsed and drooping
sideways, flour bursting into warm window light. Warm 3D
animated-film concept style, one clear comic idea.

This program verifies entry.png against the gate (1024x1024 PNG, at
most 1 MiB, intact chunks) and its pinned sha256, copies it to
/output/entry.png, and verifies the copy byte-for-byte with sha256.
Standard library only, no network.
"""

import binascii
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DEST = os.path.join(OUT_DIR, "entry.png")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
WIDTH = HEIGHT = 1024
EXPECTED_BYTES = 580951
EXPECTED_SHA256 = (
    "8d39da0bb8f0b5f1841783475c0149a6a7eed6d711a9b51a1f8fe3c0ee4104ec"
)


def check_png(path):
    """Assert the file is a 1024x1024 PNG within the gate's size limit."""
    size = os.path.getsize(path)
    assert 0 < size <= MAX_BYTES, f"entry.png is {size} bytes (max {MAX_BYTES})"
    with open(path, "rb") as fh:
        head = fh.read(24)
    assert head[:8] == PNG_MAGIC, "entry.png is not a PNG"
    width, height = struct.unpack(">II", head[16:24])
    assert (width, height) == (WIDTH, HEIGHT), (
        f"entry.png is {width}x{height} (need {WIDTH}x{HEIGHT})"
    )
    return size, width, height


def check_chunks(path):
    """Walk the PNG chunk list: IHDR first, IEND last, CRCs intact."""
    with open(path, "rb") as fh:
        data = fh.read()
    assert data[:8] == PNG_MAGIC, "bad PNG signature"
    pos = 8
    kinds = []
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos : pos + 4])[0]
        kind = data[pos + 4 : pos + 8]
        body = data[pos + 8 : pos + 8 + length]
        crc_stored = struct.unpack(
            ">I", data[pos + 8 + length : pos + 12 + length]
        )[0]
        assert binascii.crc32(kind + body) & 0xFFFFFFFF == crc_stored, (
            f"CRC mismatch in chunk {kind!r}"
        )
        kinds.append(kind)
        pos += 12 + length
        if kind == b"IEND":
            break
    assert kinds and kinds[0] == b"IHDR", "first chunk must be IHDR"
    assert kinds[-1] == b"IEND", "last chunk must be IEND"
    assert pos == len(data), "trailing bytes after IEND"
    return kinds


def check_ihdr(path, chunks):
    """Sanity-check the IHDR fields and that image data is present."""
    assert b"IDAT" in chunks, "entry.png has no IDAT image data"
    with open(path, "rb") as fh:
        head = fh.read(33)
    # IHDR body: width, height, bit depth, colour type, compression,
    # filter, interlace -- the last three must be 0, 0, and 0 or 1.
    bit_depth, colour_type = head[24], head[25]
    assert bit_depth in (1, 2, 4, 8, 16), f"odd bit depth {bit_depth}"
    assert colour_type in (0, 2, 3, 4, 6), f"odd colour type {colour_type}"
    assert head[26] == 0 and head[27] == 0, "bad compression/filter byte"
    assert head[28] in (0, 1), "bad interlace byte"
    if colour_type == 3:
        assert b"PLTE" in chunks, "palette image without a PLTE chunk"
    return bit_depth, colour_type


def describe_entry(size, width, height, chunks):
    """One-line summary of the gate facts, for the run log."""
    idat = sum(1 for kind in chunks if kind == b"IDAT")
    palette = "palette" if b"PLTE" in chunks else "truecolour"
    return (
        f"square {width}x{height} {palette} PNG, {size} bytes, "
        f"{len(chunks)} chunks with {idat} IDAT part(s)"
    )


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print(f"missing entry image: {SOURCE}", file=sys.stderr)
        return 1
    size, width, height = check_png(SOURCE)
    assert size == EXPECTED_BYTES, (
        f"entry.png is {size} bytes (expected {EXPECTED_BYTES})"
    )
    chunks = check_chunks(SOURCE)
    check_ihdr(SOURCE, chunks)
    assert sha256(SOURCE) == EXPECTED_SHA256, "entry.png sha256 mismatch"
    print(describe_entry(size, width, height, chunks))
    print(f"PNG chunks verified: {len(chunks)} chunks, IHDR..IEND, CRCs intact")
    print(f"entry.png checked: PNG {width}x{height}, {size} bytes, within gate limits")
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    assert os.path.getsize(DEST) == size, "copied size mismatch"
    digest = sha256(SOURCE)
    assert sha256(DEST) == digest, "copied bytes mismatch"
    print(f"wrote {DEST}: PNG {width}x{height}, {size} bytes, sha256 {digest}, verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
