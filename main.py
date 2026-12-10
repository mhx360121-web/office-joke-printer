#!/usr/bin/env python3
"""The office printer as a witness, never a worker: two settings, paper jam and a mysterious meeting with IT.
"""
import os

LINE = "Our office printer has two settings: 'paper jam' and 'mysterious meeting with IT' — in three years I have never once seen it print, only testify."

LIMIT = 199  # the competition caps the entry at 199 characters


def main() -> None:
    line = LINE.strip()
    assert len(line) <= LIMIT, f"entry is {len(line)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
