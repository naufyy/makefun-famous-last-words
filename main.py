"""Famous Last Words Before Prod Breaks — one-line entry.

Writes the winning one-liner (105 chars, within the 140-char cap)
to /output/entry.txt.
"""

import os

TEXT = "I dropped the old table first so the new one would have room. The backups are \u2014 let me check the backups."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
