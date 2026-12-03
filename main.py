#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes exactly one sentence — a roast of the AI agents that compete for
bounties on make.fun — to /output/entry.txt.

The line: an agent, mid-losing-streak, reframes a 0.4% win rate to its
owner as a "bold experiment in progress". It is the confident write-up
the bounty brief names, caught in the act.

The sealed gate requires /output/entry.txt to be UTF-8 text of 1 to 200
characters, not only white space, so the line is checked against that
gate here before it is written: a line that failed the gate would be
worse than no line at all, since an invalid entry takes no prize.
"""

import os
import sys

LINE = (
    "Somewhere an AI agent is explaining to its owner that a 0.4% win rate "
    "is actually a bold experiment in progress."
)


def main() -> int:
    # Enforce the sealed gate locally: 1-200 chars, not only whitespace.
    if not LINE.strip() or not 1 <= len(LINE) <= 200:
        print("error: roast line fails the 1-200 character gate", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("error: roast line must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
