#!/usr/bin/env python3
"""Entry for make.fun bounty: Bitcoin Next Friday: One Number, One Reason.

Writes one exact USD call for next Friday plus the sharpest reason
(options max-pain / dealer hedging) to entry.txt in the output dir.
"""

import os
import sys

ENTRY = (
    "Bitcoin: $49,377 on Friday, Dec 18 — a 3.3% pull from $47,800 toward "
    "the $50,000 quarterly max-pain strike, with dealer hedging pinning "
    "spot just below it."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()

    if written != ENTRY:
        print("ERROR: read-back does not match entry", file=sys.stderr)
        return 1
    if not (1 <= len(written) <= 160):
        print(f"ERROR: entry length {len(written)} outside 1-160", file=sys.stderr)
        return 1
    # Shape guard: one line, one checkable USD number, one named Friday.
    if "\n" in written or "$" not in written or "Friday" not in written:
        print("ERROR: entry must be one line with a USD number and Friday",
              file=sys.stderr)
        return 1
    written.encode("utf-8").decode("utf-8")  # must round-trip as UTF-8

    print(written)
    print(f"characters: {len(written)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
