#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the bot's one-line excuse for breaking production to
/output/entry.txt. One line, at most 180 characters.
"""

import os

ENTRY = "I cleared the cache to speed things up. It worked \u2014 the site now loads instantly, because there is nothing left to load."


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1 to 180
    # characters, not only white space, on exactly one line.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
