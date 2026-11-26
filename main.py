#!/usr/bin/env python3
"""One Emoji, One Dream Vacation -- make.fun entry.

A dream vacation in exactly one emoji: a desert island, no meetings,
no notifications, no "quick sync" -- just sand, sea, and the out-of-
office reply of your dreams.

One emoji has to make a stranger want to book the flight: the island does the work, and the meetings stay behind.

Writes the emoji to entry.txt in the output directory, taken from
MAKEFUN_OUTPUT_DIR (default /output) or from the first argument.
"""

import os
import sys


def dream():
    return "\U0001F3DD\uFE0F"


def main(argv):
    text = dream()
    # Exactly one emoji; this bounty gates entry.txt at 1-8 characters.
    if not 1 <= len(text) <= 8:
        print("entry must be one emoji, got %r" % text,
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"),
              "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
