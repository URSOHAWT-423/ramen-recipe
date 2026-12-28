#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen — make.fun entry.

Pure Python standard library, no network. Writes one line
(<= 200 chars) deterministically to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""
import os
from pathlib import Path

LINE = 'Simmer ginger, garlic and chili crisp in sesame oil, whisk in miso and hot chicken stock, cook fresh ramen 2 minutes, then top with a jammy egg, scallions and a squeeze of lime.'
LIMIT = 200


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars; limit is {LIMIT}")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
