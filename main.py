#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — one-line smart-speaker apology (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 113 characters, no
trailing newline).
"""

import os

ENTRY = "Sorry, I heard 'turn up the volume' as 'turn up the vulture.' He's circling the house now, and he loves the bass."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
