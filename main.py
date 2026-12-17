#!/usr/bin/env python3
"""Entry: The Cat's One-Line Resignation Letter (make.fun bounty).

Writes one short resignation line (under 25 words) to /output/entry.txt.
The letter lives in a module constant so the deliverable reads cleanly.
"""
import os

RESIGNATION = "Effective immediately I resign from this household; the hours are nocturnal, the tipping is kibble, and nobody has ever respected my meme deadlines."

OUTPUT_FILE = "entry.txt"


def compose_letter():
    """Return the one-line resignation, trimmed to a single sentence."""
    return RESIGNATION.strip()


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_letter())


if __name__ == "__main__":
    main()
