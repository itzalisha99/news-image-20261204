#!/usr/bin/env python3
"""news-image-20261204 v2: copy the pre-rendered entry image to /output.

The picture (50 verified Friday 4 December 2026 stories) is painted ahead
of time by draw_entry.py and shipped in this repository as entry.png.
This program only copies that file into the output directory, after
checking it is a whole, in-limits PNG. Standard library only, no
network, and the same bytes on every run.
"""

import hashlib
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"
IEND_TAIL = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def load_entry():
    try:
        with open(ENTRY, "rb") as handle:
            return handle.read()
    except OSError as exc:
        fail("cannot read entry.png: %s" % exc)


def validate_png(data):
    """Check the whole file: signature, size, dimensions, chunk CRCs, IEND.

    Returns (width, height, chunk_count). Any problem stops the run
    before anything is written, so a broken image never reaches /output.
    """
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1048576 byte cap" % len(data))
    if len(data) < 33 or data[:8] != PNG_SIG:
        fail("entry.png does not start with the PNG signature")
    if data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk where one belongs")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        fail("entry.png is %dx%d, over the 1024x1024 cap" % (width, height))
    if data[-12:] != IEND_TAIL:
        fail("entry.png does not end with a whole IEND chunk")
    pos = 8
    kinds = []
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            fail("entry.png chunk %r runs past the end of the file" % kind)
        body = data[pos + 4:end - 4]
        stored = struct.unpack(">I", data[end - 4:end])[0]
        if stored != (zlib.crc32(body) & 0xFFFFFFFF):
            fail("entry.png chunk %r has a bad CRC" % kind)
        kinds.append(kind)
        pos = end
        if kind == b"IEND":
            break
    if pos != len(data):
        fail("entry.png has %d trailing bytes after IEND" % (len(data) - pos))
    if not kinds or kinds[0] != b"IHDR" or kinds[-1] != b"IEND":
        fail("entry.png does not start with IHDR and end with IEND")
    return width, height, len(kinds)


def verify_written(target, expected_digest, expected_len):
    """Post-write read-back: the file on disk must be byte-identical to
    what was checked, and it must still validate as a whole PNG on its
    own. A copy that silently truncated or garbled on disk fails here
    instead of reaching the grader."""
    try:
        with open(target, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        fail("cannot read back %s: %s" % (target, exc))
    if len(written) != expected_len:
        fail("read-back of %s is %d bytes, expected %d"
             % (target, len(written), expected_len))
    if hashlib.sha256(written).hexdigest() != expected_digest:
        fail("read-back of %s does not match entry.png" % target)
    validate_png(written)


def main():
    data = load_entry()
    width, height, nchunks = validate_png(data)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    digest = hashlib.sha256(data).hexdigest()
    verify_written(target, digest, len(data))
    print("wrote %s (%dx%d, %d bytes, %d chunks, sha256 %s)"
          % (target, width, height, len(data), nchunks, digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
