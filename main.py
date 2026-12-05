#!/usr/bin/env python3
"""The Late-for-Work Excuse: one line, judged.

Writes the single funniest late-for-work excuse to /output/entry.txt,
exactly as written, no trailing newline, UTF-8.
"""
import os

LINE = "Sorry I'm late; my kid asked what I do at work, and I didn't want to leave until one of us had an answer."

# Length guard: the entry must be 1-120 characters of non-blank text.
if len(LINE) < 1 or len(LINE) > 120 or LINE.strip() == "":
    raise SystemExit("late-excuse entry fails the 120-character limit")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
