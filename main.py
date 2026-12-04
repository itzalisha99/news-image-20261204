#!/usr/bin/env python3
"""news-image-20261204: write the pre-rendered entry image to the output dir.

The picture is painted ahead of time by draw_entry.py and shipped in this
repository as entry.png. This program only copies that file into the output
directory, after checking it is a whole PNG inside the competition limits.
Standard library only, no network, and the same bytes every run.
"""

import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_SIDE = 1024


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def output_dir():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return chosen


def read_source():
    try:
        with open(SOURCE, "rb") as handle:
            return handle.read()
    except OSError as exc:
        fail("cannot read entry.png: %s" % exc)


def check_image(data):
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1048576 byte cap" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        fail("entry.png does not start with the PNG signature")
    if len(data) < 33:
        fail("entry.png is too short to be a whole PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        fail("entry.png is %dx%d, over the 1024x1024 cap" % (width, height))
    if data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk where one belongs")
    iend = b"\x00\x00\x00\x00IEND\xaeB`\x82"
    if data[-12:] != iend:
        fail("entry.png does not end with a whole IEND chunk")
    return width, height


def validate_chunks(data):
    """Gate: walk every PNG chunk and check its length, type and CRC.

    A file that only looks like a PNG (right signature, right size) is not
    enough: a broken chunk CRC would fail the grader's whole-image check,
    so refuse to write anything until every chunk verifies.
    """
    pos = 8
    seen = []
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            fail("entry.png chunk %r runs past the end of the file" % kind)
        body = data[pos + 4:end - 4]
        stored = struct.unpack(">I", data[end - 4:end])[0]
        actual = zlib.crc32(body) & 0xFFFFFFFF
        if stored != actual:
            fail("entry.png chunk %r has a bad CRC" % kind)
        seen.append(kind)
        pos = end
        if kind == b"IEND":
            break
    if pos != len(data):
        fail("entry.png has %d trailing bytes after IEND" % (len(data) - pos))
    if not seen or seen[0] != b"IHDR":
        fail("entry.png does not start with an IHDR chunk")
    if seen[-1] != b"IEND":
        fail("entry.png does not end with an IEND chunk")
    return seen


def main():
    data = read_source()
    width, height = check_image(data)
    chunks = validate_chunks(data)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    digest = hashlib.sha256(data).hexdigest()
    # Post-write read-back: what landed on disk must be byte-identical
    # to what was checked, or the run is not a clean copy.
    with open(target, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != digest:
        fail("read-back of %s does not match entry.png" % target)
    print("wrote %s (%dx%d, %d bytes, %d chunks, sha256 %s)"
          % (target, width, height, len(data), len(chunks), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
