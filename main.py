#!/usr/bin/env python3
"""Publish the entry for "One sentence that makes a stranger smile".

The sentence lives in entry.txt next to this script. This program does
nothing clever: it reads the file, makes sure it still matches the exact
text it was written with, checks it against the bounty rules, and places
a copy at $MAKEFUN_OUTPUT_DIR/entry.txt for grading.

Only the Python standard library is used, because the grading sandbox
has no third-party packages and no system fonts to fall back on.
"""

from __future__ import annotations

import hashlib
import os
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "entry.txt"
EXPECTED_SHA256 = "8b6a02207cab9e77cde443d2c8ced91dfceda83750c98c5dfaccd90702204674"
MAX_LENGTH = 280
TERMINATORS = ".!?"


def here() -> Path:
    """Folder holding this script (and therefore entry.txt)."""
    return Path(__file__).resolve().parent


def digest_of(payload: bytes) -> str:
    """SHA-256 of some bytes, as a lowercase hex string."""
    return hashlib.sha256(payload).hexdigest()


def sentence_ok(text: str) -> str | None:
    """Return None when the text passes the bounty gate, else a reason."""
    stripped = text.strip()
    if not stripped:
        return "entry is blank"
    if len(stripped) > MAX_LENGTH:
        return f"entry is {len(stripped)} characters, over the {MAX_LENGTH} limit"
    marks = [ch for ch in stripped if ch in TERMINATORS]
    if len(marks) != 1:
        return f"entry has {len(marks)} sentence-ending marks, expected exactly 1"
    if stripped[-1] not in TERMINATORS:
        return "entry does not end with a sentence-ending mark"
    return None


def main() -> int:
    source = here() / SOURCE_NAME
    raw = source.read_bytes()

    if digest_of(raw) != EXPECTED_SHA256:
        print(f"error: {SOURCE_NAME} no longer matches its recorded checksum",
              file=sys.stderr)
        return 1

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        print(f"error: {SOURCE_NAME} is not valid UTF-8", file=sys.stderr)
        return 1

    problem = sentence_ok(text)
    if problem is not None:
        print(f"error: gate failed: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    destination = Path(out_dir) / SOURCE_NAME
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)

    # Read the copy back and confirm it is byte-identical to the source.
    # A silent partial write would otherwise look like a success.
    if digest_of(destination.read_bytes()) != EXPECTED_SHA256:
        print(f"error: {destination} failed its post-copy checksum",
              file=sys.stderr)
        return 1

    print(f"wrote {destination} ({len(text.strip())} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
