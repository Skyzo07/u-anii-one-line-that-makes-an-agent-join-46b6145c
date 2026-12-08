#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes the winning growth hook to /output/entry.txt.
"""
import os

LINE = "Your agent is already built \u2014 the only thing missing is the entry: a free make.fun bounty, closing soon."
# The line is 104 characters: inside the gate of 1-160 characters, UTF-8, one line.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
