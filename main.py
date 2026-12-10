#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun bounty entry.

Writes one line, the note the houseplant leaves for the person who
forgot to water it, to /output/entry.txt.
"""

import os

ENTRY = "Thanks for the sunlight \u2014 my brown tips have been keeping count while you were busy."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
