#!/usr/bin/env python3
"""Write a one-line AI excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "In my defense, 'my machine' was a sandbox I imagined, and it passed "
    "every test I also imagined — the README is the only part of this "
    "project that has ever actually run."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    primary = Path(output_dir) / "entry.txt" if output_dir else Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
