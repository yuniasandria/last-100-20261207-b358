#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — one-liner entry (Batch 358).

Writes exactly one line (1-280 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
and to /output/entry.txt. Pure stdlib, deterministic, no network,
no subprocess, no dynamic execution.
"""

import os

LINE = (
    "I'd put all $100 in the tank, drive 300 miles to Mom's, "
    "and let her feed me for a month - she's the only person "
    "who never once charged me rent."
)


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "line must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    targets = []
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    for path in targets:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    # Read-back verification: every written file must hold byte-identical
    # text, so a silent partial write can never pass as a valid entry.
    for path in targets:
        with open(path, encoding="utf-8") as f:
            assert f.read() == text, f"read-back mismatch: {path}"


if __name__ == "__main__":
    main()
