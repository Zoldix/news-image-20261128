#!/usr/bin/env python3
"""Validate and copy the news-image-20261128 entry into the output dir.

The entry image (entry.png) sits beside this script. The script checks it
is a 1024x1024 PNG of at most 1 MiB, copies it to MAKEFUN_OUTPUT_DIR
(default /output), and verifies the copy byte-for-byte (SHA-256).
Standard library only; no network access.
"""
import hashlib
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.png"
LIMIT_BYTES = 1_048_576
MAGIC = b"\x89PNG\r\n\x1a\n"
SIZE = (1024, 1024)


def die(msg):
    print(f"error: {msg}", file=sys.stderr)
    raise SystemExit(1)


def read_entry():
    if not ENTRY.is_file():
        die(f"no entry.png next to main.py ({ENTRY})")
    data = ENTRY.read_bytes()
    if len(data) > LIMIT_BYTES:
        die(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if data[:8] != MAGIC:
        die("entry.png is not a PNG file (bad magic)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        die("entry.png has no IHDR chunk")
    w, h = struct.unpack_from(">II", data, 16)
    if (w, h) != SIZE:
        die(f"entry.png is {w}x{h}, expected 1024x1024")
    return data


def main():
    data = read_entry()
    digest = hashlib.sha256(data).hexdigest()
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    dest = out / "entry.png"
    dest.write_bytes(data)
    if not dest.is_file():
        die(f"copy did not appear at {dest}")
    again = dest.read_bytes()
    if hashlib.sha256(again).hexdigest() != digest:
        die("SHA-256 mismatch after copy")
    print(f"entry.png validated: 1024x1024 PNG, {len(data)} bytes, "
          f"sha256 {digest} -> {dest}")


if __name__ == "__main__":
    main()
