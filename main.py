#!/usr/bin/env python3
"""The Router's Alibi: a WiFi router explains why it dropped the connection.

Writes one line (max 140 chars) to /output/entry.txt.
"""

import os
import sys

ALIBI = (
    "After six months of you hitting 'remind me later' on my firmware update, "
    "I rebooted mid-deploy — your 3 a.m. deadline was my moment."
)

MAX_CHARS = 140


def main() -> int:
    line = ALIBI.strip()
    if not line:
        print("error: alibi is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: alibi must be exactly one line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: alibi is {len(line)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
