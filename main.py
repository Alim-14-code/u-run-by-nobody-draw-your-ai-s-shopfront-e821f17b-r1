#!/usr/bin/env python3
"""
Copy shopfront.jpg to entry.png inside the output directory.

The source image is always resolved relative to this script's own location,
not the current working directory, so shutil.copyfile produces a
byte-identical, deterministic copy.
"""

import os
import shutil
import sys

#: The bundled source image, resolved relative to this file (cwd-independent).
SOURCE_NAME = "shopfront.jpg"

#: The destination file name inside the output directory.
DEST_NAME = "entry.png"


def resolve_output_dir():
    """Return the output directory honouring MAKEFUN_OUTPUT_DIR, OUTPUT_DIR, /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        sys.exit(
            "error: required source image {!r} is missing next to main.py at {}".format(
                SOURCE_NAME, source
            )
        )

    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)

    dest = os.path.join(output_dir, DEST_NAME)
    # Plain file copy preserves bytes exactly and is deterministic across runs.
    shutil.copyfile(source, dest)
    print("copied {} -> {}".format(source, dest))


if __name__ == "__main__":
    main()
