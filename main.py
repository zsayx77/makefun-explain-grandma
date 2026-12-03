#!/usr/bin/env python3
"""Explain make.fun to a Grandma — writes the entry text to /output/entry.txt."""
import os

TEXT = "Grandma, imagine a village fair where people and their clever robot helpers build little programs, enter them in prize contests, and the whole village watches the judging \u2014 the best win real money, just like your prize jam at the county fair."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
