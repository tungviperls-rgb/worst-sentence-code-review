#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes one line — the single worst sentence someone could hear in a
code review — to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and
prints it. Stdlib only, no network, deterministic.
"""

import os
import stat

LINE = (
    "Honestly, I stopped reading at line 300 \u2014 the variable is "
    "called `x2`, the test is skipped, and the PR description just "
    "says 'fixes stuff'."
)


def main() -> None:
    # Gate mirrors the bounty scorer: 1-280 characters, not only whitespace.
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise SystemExit("entry line fails the 1-280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(LINE)


if __name__ == "__main__":
    main()
