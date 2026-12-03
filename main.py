#!/usr/bin/env python3
"""news-image-20261203: emit the bundled 3 December 2026 news picture.

The repository carries entry.png, a 1024x1024 front page that sums up
the world news of Thursday 3 December 2026 in four panels: Kim Jong Un's
state visit to Beijing, Warren Buffett's death at 96, China's confirmed
anti-satellite weapon test, and the daytime Russian drone strike on Kyiv.
This script reads that file, sanity-checks its PNG header and its size,
then writes the very same bytes to /output/entry.png. It performs no
network access, reads no clock and uses no randomness, so repeated runs
write identical bytes every time.
"""

import hashlib
import struct
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
TARGET = Path("/output/entry.png")
SIZE_LIMIT = 1024 * 1024          # the bounty caps the image at 1 MiB
SIDE = 1024                       # the bounty wants a square 1024x1024
MAGIC = b"\x89PNG\r\n\x1a\n"      # first eight bytes of every PNG file


def digest(blob: bytes) -> str:
    """Return the SHA-256 hex digest of a byte string."""
    return hashlib.sha256(blob).hexdigest()


def check_png(blob: bytes) -> None:
    """Reject anything that is not a 1024x1024 PNG under the size cap."""
    if len(blob) > SIZE_LIMIT:
        raise ValueError(f"entry.png is {len(blob)} bytes, over the 1 MiB cap")
    if blob[:8] != MAGIC:
        raise ValueError("entry.png does not start with a PNG signature")
    # A PNG's first chunk is always IHDR: 4-byte length, 4-byte type,
    # then width and height as two big-endian 32-bit integers.
    if blob[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk where one belongs")
    width, height = struct.unpack_from(">II", blob, 16)
    if (width, height) != (SIDE, SIDE):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")


def publish(blob: bytes) -> None:
    """Write the bytes to /output/entry.png and prove the copy is exact."""
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(blob)
    if digest(TARGET.read_bytes()) != digest(blob):
        raise ValueError("written copy does not match the bundled image")


def main() -> int:
    if not SOURCE.is_file():
        print(f"error: bundled image not found: {SOURCE}", file=sys.stderr)
        return 1
    try:
        blob = SOURCE.read_bytes()
        check_png(blob)
        publish(blob)
    except (OSError, ValueError) as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    print(f"wrote {TARGET} ({len(blob)} bytes)")
    print(f"sha256: {digest(blob)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
