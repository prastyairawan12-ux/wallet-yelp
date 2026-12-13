#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes the single entry line to /output/entry.txt as UTF-8,
with mode 0644, and verifies the result before exiting.
Deterministic; standard library only.
"""

import os
import stat

ENTRY = (
    "★☆☆☆☆ I guarded his emergency $20 through two winters; "
    "he spent it on 1 a.m. bubble tea, kept the receipt in me "
    "as a souvenir, and still pays by phone like I'm decorative."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry() -> None:
    """Write ENTRY directly to the output path (no temp-file rename,
    so the file does not inherit a private 0600 mode)."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


def verify_entry() -> None:
    """Fail loudly if the written file drifts from the entry rules."""
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-199 chars")
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        raise ValueError("written bytes do not match the entry line")
    if b"\n" in written:
        raise ValueError("entry must be a single line, no newline")
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise ValueError(f"unexpected mode {oct(mode)}, expected 0o644")


def main() -> None:
    write_entry()
    verify_entry()


if __name__ == "__main__":
    main()
