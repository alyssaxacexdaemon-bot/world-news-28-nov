#!/usr/bin/env python3
"""Entry program for the 28 Nov news image bounty (news-image-20261128).

Copies the pre-built entry.png (in this repo, next to this file) into the
output directory. The image is a fixed, verified one-pager of 28 November
2026 world news; this program only copies it, with size and sha256 checks
before and after, so the grader's two runs are byte-identical.
Standard library only.
"""
import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "866b9ecb49975397ff5204a811dc2cc045782e2e2e7376f20e7222f01a34e783"
EXPECTED_SIZE = 977737
FILENAME = "entry.png"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), FILENAME)
    # The grader sets MAKEFUN_OUTPUT_DIR; /output is the documented default.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isfile(src):
        print(f"missing {src}", file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size != EXPECTED_SIZE:
        print(f"size mismatch: {size} != {EXPECTED_SIZE}", file=sys.stderr)
        return 1
    if sha256_of(src) != EXPECTED_SHA256:
        print("sha256 mismatch on source", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, FILENAME)
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != EXPECTED_SIZE:
        print("size mismatch after copy", file=sys.stderr)
        return 1
    if sha256_of(dst) != EXPECTED_SHA256:
        print("sha256 mismatch after copy", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({EXPECTED_SIZE} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
