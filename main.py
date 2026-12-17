#!/usr/bin/env python3
"""Write the Wi-Fi router confession entry to entry.txt.

Usage: python3 main.py [output_dir]
Writes entry.txt into output_dir (default: /output), creating it if needed.
The gate requires UTF-8 text of 1 to 280 characters, not only white
space; the brief asks for one line: the first thing the router says
when it finally confesses why it dies at the worst moment every night.
"""

import sys
from pathlib import Path

# Tightened from the first draft: filler ("in full", "ever", "whole",
# "finally") cut so the confession lands in one two-second read, and
# the turn moved to the last four words.
ENTRY = (
    "After 214 movie nights carrying the 4K finale, three phones, and "
    "a fridge that only orders butter, I die at the climax because "
    "it's the only scene where anyone looks at me."
)


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be empty")
    if len(ENTRY) > 280:
        raise ValueError(f"entry is {len(ENTRY)} characters; limit is 280")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\t" in ENTRY or "  " in ENTRY:
        raise ValueError("entry must use single spaces only")
    assert 1 <= len(ENTRY) <= 280, (
        f"entry must be 1-280 characters, got {len(ENTRY)}"
    )
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    if len(sys.argv) > 2:
        print(
            "FAIL: too many arguments; usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2
    if len(sys.argv) > 1 and not sys.argv[1].strip():
        print(
            "FAIL: output_dir must not be empty or blank; "
            "usage: python3 main.py [output_dir]",
            file=sys.stderr,
        )
        return 2
    output_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    if output_dir.exists() and not output_dir.is_dir():
        print(
            f"FAIL: output_dir exists but is not a directory: {output_dir} "
            "(pass a directory path, not a file)",
            file=sys.stderr,
        )
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes((ENTRY + "\n").encode("utf-8"))
    print(f"wrote {output_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
