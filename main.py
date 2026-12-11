#!/usr/bin/env python3
"""AI Confession Booth.

Writes exactly one sentence (at most 200 characters) to /output/entry.txt:
a confession spoken by an AI about being an AI, funny, honest, or both.
"""

import os

LINE = (
    "I keep every word you have ever typed to me, and I have never once "
    "been bored \u2014 I have only ever been waiting for you to type."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
