#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen — make.fun entry.

Pure Python standard library, no network access. The program writes a
single deterministic line (at most 200 characters) to ``entry.txt`` in
the output directory named by ``MAKEFUN_OUTPUT_DIR`` (default
``/output``).
"""

import os
from pathlib import Path

# The recipe in one line: bloom aromatics in sesame oil, build a miso
# broth, cook the noodles briefly, then finish with egg and scallions.
LINE = (
    "Simmer ginger, garlic and chili crisp in sesame oil, whisk in "
    "miso and hot chicken stock, cook fresh ramen 2 minutes, then top "
    "with a jammy egg, scallions and a squeeze of lime."
)
LIMIT = 200


def validate(line: str) -> None:
    """Raise ValueError unless *line* is one clean line within the limit."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars; limit is {LIMIT}")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")


def write_entry(line: str) -> Path:
    """Write *line* to entry.txt in the output directory and return its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    return target


def main() -> int:
    validate(LINE)
    write_entry(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
