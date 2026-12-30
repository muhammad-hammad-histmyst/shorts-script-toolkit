#!/usr/bin/env python3
"""Shorts Script Toolkit.

A small, dependency-free helper for short-form video creators:
- count script words
- estimate spoken duration
- split a script into 3-4 word caption chunks
- check the opening hook length

Usage:
    python3 shorts_script_toolkit.py "Your script text here"
    python3 shorts_script_toolkit.py --file script.txt --wpm 165
"""

from __future__ import annotations

import argparse
import re
import sys


def words(text: str) -> list[str]:
    return re.findall(r"\S+", text.strip())


def caption_chunks(text: str, size: int = 4) -> list[str]:
    ws = words(text)
    return [" ".join(ws[i:i + size]) for i in range(0, len(ws), size)]


def analyse(text: str, wpm: int = 165) -> dict:
    ws = words(text)
    count = len(ws)
    seconds = (count / wpm * 60) if wpm else 0
    hook = " ".join(ws[:12])
    return {
        "words": count,
        "estimated_seconds": round(seconds, 1),
        "hook_first_12_words": hook,
        "caption_chunks": caption_chunks(text),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyse a short-form video script.")
    parser.add_argument("text", nargs="?", help="Script text")
    parser.add_argument("--file", help="Path to a .txt script file")
    parser.add_argument("--wpm", type=int, default=165, help="Speaking speed, words per minute")
    args = parser.parse_args()

    if args.file:
        with open(args.file, encoding="utf-8") as fh:
            text = fh.read()
    elif args.text:
        text = args.text
    else:
        parser.error("Give script text or --file script.txt")

    result = analyse(text, args.wpm)
    print(f"Words: {result['words']}")
    print(f"Estimated duration: {result['estimated_seconds']} seconds at {args.wpm} wpm")
    print(f"Hook (first 12 words): {result['hook_first_12_words']}")
    print("\nCaption chunks (4 words each):")
    for chunk in result["caption_chunks"]:
        print(f"- {chunk}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
