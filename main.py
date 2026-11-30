#!/usr/bin/env python3
"""The Funniest Deadline Excuse - entry program for make.fun.

Writes one line (at most 120 characters) to /output/entry.txt.
The line is the funniest excuse a human gives for missing a deadline.
"""
import os

LINE = "My cat sat on my keyboard and emailed the draft to my ex instead of my boss."
# 76 characters: a concrete, human detail (the cat, the wrong recipient),
# spoken the way a real person would say it out loud.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
