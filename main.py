#!/usr/bin/env python3
"""Copy entry.txt to the make.fun output directory.

Stdlib only, no network. The entry is a single line to send back to
your younger self (one sentence, at most 200 characters).
"""

import hashlib
import os
import shutil
import sys


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    if not os.path.isfile(src):
        print("entry.txt is missing", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")

    shutil.copyfile(src, dst)
    if sha256(src) != sha256(dst):
        print("copy is not byte-identical", file=sys.stderr)
        return 1
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
