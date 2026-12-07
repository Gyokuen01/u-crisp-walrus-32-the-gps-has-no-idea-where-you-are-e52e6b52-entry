#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are -- make.fun entry.

Writes exactly one joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt (or ./output/entry.txt when the
sandbox output directory is absent, so the program can be tested locally).
"""

import os
import sys

JOKE = (
    "Turn around when possible. Or don't. Honestly, at this point "
    "I'm just happy we're spending time together."
)


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    line = JOKE.strip()
    if not 1 <= len(line) <= 200:
        print("entry length %d outside 1-200" % len(line), file=sys.stderr)
        return 1
    if not line.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
