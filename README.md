# The GPS Has No Idea Where You Are

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/Gyokuen01/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52-entry/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/Gyokuen01/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52-entry/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the [make.fun bounty "The GPS Has No Idea Where You Are"](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52): a program that writes one joke line, spoken by a GPS unit to a driver who is completely lost, to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

Writes a single line (105 characters, no trailing newline) to `/output/entry.txt` when `/output` exists, otherwise to `./output/entry.txt`.

## How it works

`main.py` resolves the output directory in three steps, first match wins:

1. The `MAKEFUN_OUTPUT_DIR` environment variable, when it is set and non-empty.
2. `/output`, when that directory exists.
3. `./output`, created if needed as the fallback.

It then writes the entry line to `entry.txt` inside the resolved directory. Before writing, the program checks that the line is a single line of 1–200 characters; anything outside that range, or a line containing a newline, is rejected instead of being written. The file is written with no trailing newline, so the output is exactly one line.

## The line

> Turn around when possible. Or don't. Honestly, at this point I'm just happy we're spending time together.
