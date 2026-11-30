#!/usr/bin/env python3
import os
LINE = "My cat sat on my keyboard and emailed the draft to my ex instead of my boss."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
if __name__ == "__main__":
    main()
