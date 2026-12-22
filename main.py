#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Printer Gave for Jamming Again.

Writes exactly one line to /output/entry.txt: the printer's own
first-person excuse for jamming again at the worst possible moment.
Python 3.13, standard library only.
"""

import os

LINE = (
    "I waited until page 47 of your 48-page boarding pass, blinked my one "
    "orange light, and swallowed it whole \u2014 the cartridge I swore was "
    "empty sends its regards."
)


def main():
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be exactly one line"
    assert len(line) <= 160, "entry is %d chars, over the 160 cap" % len(line)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    print(line)


if __name__ == "__main__":
    main()
