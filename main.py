#!/usr/bin/env python3
"""Write the one-line Taste of Home entry: one dish, one trick."""

import os
from pathlib import Path

LINE = (
    "Mom's tomato-and-egg: blister the tomatoes with a pinch of sugar "
    "until jammy, then fold the lacy scrambled eggs back in at the very "
    "end — the steam fogged Dad's glasses every single time."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"Entry must be 1..200 characters, got {len(LINE)}")
    if "\n" in LINE or LINE != LINE.strip():
        raise ValueError("Entry must be exactly one trimmed line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    if written != LINE:
        raise RuntimeError("Round-trip verification failed")
    if written.endswith("\n"):
        raise RuntimeError("Entry must not have a trailing newline")

    print(f"Wrote {len(LINE)} characters to {output_path}")


if __name__ == "__main__":
    main()
