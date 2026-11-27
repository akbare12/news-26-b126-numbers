#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261126 (b126, layout V122).

Stdlib only: the grader runs with no third-party packages installed, so this
file imports nothing but os, shutil, sys and hashlib. The front page itself
is rendered at build time by gen.py (PIL) and committed as entry.png; this
script only copies that committed image into MAKEFUN_OUTPUT_DIR.
"""
import hashlib
import os
import shutil
import sys

SRC_NAME = "entry.png"
MAX_BYTES = 1024 * 1024  # bounty cap: entry must be at most 1 MiB and 1024x1024 px


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    if not os.path.isfile(src):
        print("missing committed image: %s" % src, file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print("entry.png is %d bytes, over the 1 MiB cap" % size, file=sys.stderr)
        return 1
    if size == 0:
        print("entry.png is empty", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, SRC_NAME)
    shutil.copyfile(src, dst)
    # The grader reads the output directory after we exit, so confirm the
    # copy landed intact before reporting success.
    if not os.path.isfile(dst):
        print("copy failed: %s not created" % dst, file=sys.stderr)
        return 1
    digest = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    print("copied %s (%d bytes) -> %s" % (SRC_NAME, size, dst))
    print("sha256: %s" % digest)
    if os.path.getsize(dst) != size:
        print("size mismatch after copy", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
