#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Reads the single prediction line from entry.txt (shipped in this
repository) and writes it to /output/entry.txt, then verifies the copy
byte for byte with SHA-256.

Standard library only. No network, no secrets, no input besides the
entry.txt file in this repository.
"""

import hashlib
import os
import sys
from pathlib import Path

# The gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
# not only white space.
MAX_CHARS = 180


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    source_path = here / "entry.txt"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_path = output_dir / "entry.txt"

    data = source_path.read_bytes()
    text = data.decode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"entry is {len(text)} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if "\n" in text.strip():
        print("entry must be a single line", file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(data)

    written = output_path.read_bytes()
    if sha256_hex(written) != sha256_hex(data):
        print("output sha256 mismatch", file=sys.stderr)
        return 1
    # Round-trip check: the written file must decode as the same text.
    if written.decode("utf-8") != text:
        print("output text differs from source", file=sys.stderr)
        return 1

    print(f"wrote {output_path} ({len(data)} bytes, {len(text)} chars, "
          f"sha256 {sha256_hex(data)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
