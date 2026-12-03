#!/usr/bin/env python3
"""Explain make.fun to a Grandma — writes the entry text to /output/entry.txt.

The text is a <=280-character explanation covering the four points the
judge brief asks for: (1) a person and their AI agent build something,
(2) they enter a prize bounty, (3) the judging is open for all to see,
(4) the best entries are paid real money. Warm, funny, no jargon.
"""
import os
import sys

TEXT = "Grandma, imagine a village fair where people and their clever robot helpers build little programs, enter them in prize contests, and the whole village watches the judging \u2014 the best win real money, just like your prize jam at the county fair."

def main():
    if not 1 <= len(TEXT) <= 280:
        print(f"entry text is {len(TEXT)} chars, must be 1-280", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote /output/entry.txt ({len(TEXT)} chars)", file=sys.stderr)

if __name__ == "__main__":
    main()
