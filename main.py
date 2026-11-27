#!/usr/bin/env python3
"""Entry program for make.fun's news-image-20261127 bounty.

The entry is one image, entry.png, which sits in this repository beside
this program: a dated front page that sums up the world news of Friday
27 November 2026. The image was drawn in the session that built this
entry by art/make_image.py (kept in the repo as its source); at grade
time this program simply writes those exact bytes to the output
directory, so both grader runs produce a byte-identical file.

Standard library only, no network. The output directory is
$MAKEFUN_OUTPUT_DIR, or /output when the variable is unset.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).resolve().parent / "entry.png"
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    # The gate only accepts a whole PNG, so fail loudly rather than hand
    # over a truncated copy: the written file must carry the PNG magic
    # and exactly the source's length.
    written = target.read_bytes()
    if written[:8] != b"\x89PNG\r\n\x1a\n" or len(written) != source.stat().st_size:
        raise SystemExit("entry.png copy failed verification")


if __name__ == "__main__":
    main()
