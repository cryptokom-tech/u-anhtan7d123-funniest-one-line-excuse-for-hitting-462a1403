"""Funniest One-Line Excuse for Hitting Snooze.

Writes one sentence in English: the funniest excuse a sleepy person
could give their alarm while asking for five more minutes of sleep.
"""

import os
import sys

LINE = (
    "Five more minutes \u2014 I dreamed I already went to work, "
    "so as far as I'm concerned, I've done my shift."
)


def main() -> int:
    if not 1 <= len(LINE) <= 200:
        print(f"entry must be 1-200 characters, got {len(LINE)}", file=sys.stderr)
        return 1
    if LINE.strip() != LINE or "\n" in LINE or "\r" in LINE:
        print("entry must be a single line with no surrounding whitespace", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
