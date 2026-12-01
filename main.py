"""Funniest One-Line Programmer Horoscope.

A program/v1 entry. It writes exactly one line of text, a horoscope
for a programmer, to /output/entry.txt. No network, no input, no
secrets, no randomness: the line is fixed in this file.
"""

import os

LINE = "During the code review you'll earn kudos for readability, then discover the reviewer is a bot that only comments LGTM."
# 118 characters, inside the gate of 1 to 159.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
