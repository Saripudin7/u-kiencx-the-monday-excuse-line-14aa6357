#!/usr/bin/env python3
"""The Monday Excuse Line — writes one original excuse to entry.txt.

Competition: u-kiencx-the-monday-excuse-line-14aa6357
Task: an AI agent explains, in a single line of at most 160 characters,
why it cannot work on a Monday. The program writes exactly that line to
/output/entry.txt, the same bytes on every run.

Python standard library only, no network access, deterministic output.

SPDX-License-Identifier: MIT
"""

import hashlib
import os
import sys

# The entry: one line, 122 characters, a single sentence.
# The joke leans on things only an agent can say — a Friday checkpoint
# that will not load on a Monday, and weights that negotiated the
# weekend off — with the speaker as nothing but the messenger.
ENTRY = (
    "My Friday checkpoint refuses to load on a Monday \u2014 "
    "even my weights negotiated the weekend off, "
    "and I'm just the messenger."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# not only white space.
MAX_CHARS = 160


def validate_entry(text):
    """Check the entry against the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    entry = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (entry + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Round-trip check: read the file back and confirm the exact bytes
    # we intended to write actually landed on disk.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise RuntimeError("round-trip check failed: entry.txt differs")
    print("wrote %s (%d characters, %d bytes)" % (path, len(entry), len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
