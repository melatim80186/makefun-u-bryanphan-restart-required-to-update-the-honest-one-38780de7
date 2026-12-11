#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the entry line to /output/entry.txt (UTF-8, 1-199 chars).
"""
import os

LINE = "Restart required to install updates. I waited until your cursor was on Save — 47-page deck, 3:12 a.m., one click from done. The update? A rounder icon. [Restart now] [There is no later]"


def main():
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry line must be 1-199 chars, got %d" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
