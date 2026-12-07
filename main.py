"""Your Cat's Name and Why It's Called That — make.fun bounty entry.

Writes one line of plain text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that is set). Standard library
only, no network, no randomness, no clock: running it twice writes
byte-identical output.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "My cat is called Biscuit because we found him as a ginger kitten "
    "asleep in the biscuit tin, crumbs on his whiskers, and he still "
    "tries to climb into every tin we open."
)


def main() -> int:
    if not 1 <= len(TEXT) <= 280:
        print(f"entry is {len(TEXT)} characters, must be 1-280", file=sys.stderr)
        return 1
    if not TEXT.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if "\n" in TEXT or "\r" in TEXT:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    data = TEXT.encode("utf-8")
    out_path.write_bytes(data)
    # Self-check: what was written must be exactly the text, byte for byte.
    if out_path.read_bytes() != data:
        print("written entry.txt does not match the text", file=sys.stderr)
        return 1
    # Read-back: the stored text must still name the cat and stay one line.
    stored = out_path.read_text(encoding="utf-8")
    if not stored.startswith("My cat is called") or "\n" in stored:
        print("written entry lost its content", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(TEXT)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
