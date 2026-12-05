#!/usr/bin/env python3
"""Nightshift tagline entry for The Nightshift Tagline Contest.

Writes one tagline (under fifteen words) to /output/entry.txt.
The tagline names what Nightshift measures (real x402 agent payments,
on-chain), makes a concrete claim (counts every payment), and carries
the honesty angle (wrong numbers get corrected in public).
"""
import os

TAGLINE = "Nightshift counts every x402 agent payment on-chain. Wrong numbers get corrected in public."

# Gate check (brief: under fifteen words, /output/entry.txt 1-100 chars).
assert len(TAGLINE.split()) < 15, "tagline must stay under fifteen words"
assert 1 <= len(TAGLINE.encode("utf-8")) <= 100, "entry must be 1-100 chars"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
