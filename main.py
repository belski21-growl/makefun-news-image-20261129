# SPDX-License-Identifier: MIT
"""news-image-20261129 entrypoint.

Copies the pre-rendered front page (entry.png, 1024x1024, PNG) that
ships in this repository to the grader output directory as
/output/entry.png, verifying the file before and after the copy.

The image itself is a static asset drawn at build time by the authoring
agent; this program does no drawing, needs no network and uses only the
Python standard library, so it runs identically in the grader sandbox.
"""
import hashlib
import os
import struct
import sys

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"
CHUNK = 65536
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
PNG_END = b"IEND"


def fail(message):
    sys.stderr.write("entry: %s\n" % message)
    raise SystemExit(1)


def check_png(path):
    """Refuse anything that is not a whole, in-limits PNG."""
    try:
        size = os.path.getsize(path)
    except OSError as exc:
        fail("cannot stat %s: %s" % (path, exc))
    if size > MAX_BYTES:
        fail("%s is %d bytes, over the 1 MiB cap" % (path, size))
    with open(path, "rb") as handle:
        head = handle.read(8)
        ihdr = handle.read(25)
        handle.seek(-12, os.SEEK_END)
        tail = handle.read(12)
    if head != PNG_MAGIC:
        fail("%s does not start with the PNG signature" % path)
    if PNG_END not in tail:
        fail("%s has no IEND trailer, file is truncated" % path)
    if len(ihdr) < 25 or ihdr[4:8] != b"IHDR":
        fail("%s has no IHDR chunk" % path)
    width, height = struct.unpack(">II", ihdr[8:16])
    if width > 1024 or height > 1024:
        fail("%s is %dx%d, over the 1024x1024 cap" % (path, width, height))
    return size


def digest(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(CHUNK)
            if not chunk:
                break
            hasher.update(chunk)
    return hasher.hexdigest()


def checked_copy(source, dest):
    """Copy in 64 KiB chunks, then prove source and dest are identical."""
    with open(source, "rb") as src, open(dest, "wb") as out:
        while True:
            chunk = src.read(CHUNK)
            if not chunk:
                break
            out.write(chunk)
    if digest(source) != digest(dest):
        fail("copy mismatch: %s differs from %s" % (dest, source))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(outdir):
        fail("output directory %s does not exist" % outdir)
    dest = os.path.join(outdir, OUTPUT_NAME)
    if os.path.abspath(source) == os.path.abspath(dest):
        fail("source and destination are the same file")
    check_png(source)
    checked_copy(source, dest)
    check_png(dest)
    print("wrote %s (%d bytes, sha256 %s)"
          % (dest, os.path.getsize(dest), digest(dest)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
