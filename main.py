#!/usr/bin/env python3
# Entry runner for news-image-20261128: checks entry.png, then copies it
# to the directory the grader reads (MAKEFUN_OUTPUT_DIR, else /output).
# Pure standard library; it never touches the network.
import hashlib as _hashlib
import os as _os
import struct as _struct
import sys as _sys
from pathlib import Path as _Path

_ROOT = _Path(__file__).resolve().parent
_ENTRY = _ROOT / "entry.png"
_MAX_BYTES = 1024 * 1024
_PNG_SIG = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
_SIDE = 1024


def _fail(reason):
    _sys.stderr.write("entry error: " + reason + "\n")
    _sys.exit(1)


def _load():
    if not _ENTRY.exists():
        _fail("entry.png is not beside main.py")
    blob = _ENTRY.read_bytes()
    if len(blob) > _MAX_BYTES:
        _fail("entry.png is %d bytes, above the 1 MiB cap" % len(blob))
    if blob[:8] != _PNG_SIG:
        _fail("entry.png does not start with the PNG signature")
    if blob[12:16] != b"IHDR" or len(blob) < 33:
        _fail("entry.png is missing its IHDR chunk")
    width, height = _struct.unpack_from(">II", blob, 16)
    if width != _SIDE or height != _SIDE:
        _fail("entry.png is %dx%d, want 1024x1024" % (width, height))
    return blob


def _run():
    blob = _load()
    digest = _hashlib.sha256(blob).hexdigest()
    target_dir = _Path(_os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    target.write_bytes(blob)
    if not target.exists():
        _fail("the copy did not land at %s" % target)
    if _hashlib.sha256(target.read_bytes()).hexdigest() != digest:
        _fail("the copy's SHA-256 differs from the source")
    if target.stat().st_size != len(blob):
        _fail("the copy's size differs from the source")
    _sys.stdout.write(
        "ok: entry.png %dx%d, %d bytes, sha256 %s -> %s\n"
        % (_SIDE, _SIDE, len(blob), digest, target)
    )


if __name__ == "__main__":
    _run()
