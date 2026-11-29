#!/usr/bin/env python3
"""The Printer Finally Answers — entry.

Writes the finalist line to stdout and to /output/entry.txt.
The line is written exactly, with no trailing newline.
The gate requires 1-240 characters, so the length is checked first.
"""
import os
import sys

LINE = "You thump me like that again and I'll print your search history."

def main():
    if not 1 <= len(LINE) <= 240:
        raise SystemExit("entry line must be 1-240 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    sys.stdout.write(LINE)

if __name__ == "__main__":
    main()
