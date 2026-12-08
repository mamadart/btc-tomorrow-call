#!/usr/bin/env python3
"""Reproduce the BTC Tomorrow entry to /output/entry.txt.

Reads entry.txt from this script's own directory and writes its exact
contents to /output/entry.txt, then reads it back and fails loudly if
the output differs from the source. The entry is 1-2 sentences, well
under the 400-character bounty limit. No network access.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
DEST = Path("/output/entry.txt")


def main() -> int:
    text = SOURCE.read_text(encoding="utf-8")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(text, encoding="utf-8")
    check = DEST.read_text(encoding="utf-8")
    if check != text:
        print("ERROR: /output/entry.txt does not match entry.txt", file=sys.stderr)
        return 1
    print(f"Wrote {len(text)} characters to {DEST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
