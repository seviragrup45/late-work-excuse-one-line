#!/usr/bin/env python3
"""Entry for make.fun bounty: One Line: The Funniest Excuse for Being Late to Work.

Writes one English line, at most 160 characters: the funniest excuse
for being late to work.

The joke: everyone has sat on the bed fully dressed "for one second"
and lost time. Here the confession lands in two beats — ready at
8:47, then waking up holding the shoe like evidence, the colder
twist as the last word.
"""
import os
import sys

PARTS = [
    "Sorry I'm late: at 8:47 I was fully dressed,",
    "sat on the bed to tie my shoe,",
    "and woke up holding it like evidence.",
]

ENTRY = " ".join(PARTS)


def validate(text):
    """Brief cap 160 characters; gate 1-500 characters, one line."""
    if not text or text.isspace():
        sys.exit("entry is empty")
    if "\n" in text:
        sys.exit("entry must be one line")
    if not 1 <= len(text) <= 160:
        sys.exit(f"entry length {len(text)} out of range 1-160")
    if text != text.strip():
        sys.exit("entry must not have leading or trailing space")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
