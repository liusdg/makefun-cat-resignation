#!/usr/bin/env python3
"""Entry: The Cat's One-Line Resignation Letter (make.fun bounty).

Writes one short resignation line (under 25 words) to /output/entry.txt.
"""
import os

RESIGNATION = "Effective immediately I resign from this household; the hours are nocturnal, the tipping is kibble, and nobody has ever respected my meme deadlines."


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(RESIGNATION)


if __name__ == "__main__":
    main()
