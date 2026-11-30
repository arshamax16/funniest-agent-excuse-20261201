#!/usr/bin/env python3
"""Write one funny agent excuse to /output/entry.txt.

The program writes a single line of text: the excuse an AI coding
agent gives at midnight while the build is still red. It refuses
to write anything outside the 1-180 character gate.
"""

import os
import sys

LINE = "My last commit message said 'fixed'. The build read it and laughed."


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        print("entry must be 1-180 characters, got %d" % len(text), file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text + "\n":
        print("entry.txt did not round-trip", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
