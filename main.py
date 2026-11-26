#!/usr/bin/env python3
"""Writes the one-line forecast entry to /output/entry.txt.

Single line, 99 characters, within the 120-character gate.
"""

import os

ENTRY = "Zorbania: heavy regret falling after lunch, with a 90% chance of Tuesdays. Umbrellas will not help."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
