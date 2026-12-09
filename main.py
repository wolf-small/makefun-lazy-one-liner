#!/usr/bin/env python3
"""The Funniest Lazy One-Liner (make.fun bounty u-pad1221).

Writes a single original one-liner about being lazy to entry.txt.
The line is validated against the competition gate before writing:
  - exactly one sentence
  - 1 to 200 characters
  - non-whitespace

Stdlib only. No network, no input files, no secrets.
"""

import os
import re
import sys

LINE = (
    "I automated my job so well that I now finish a 40-hour week in 12 minutes, "
    "and I spend the other 39 hours and 48 minutes napping in the chair I "
    "automated it from."
)

MAX_CHARS = 200


def sentence_count(text):
    """Count sentences by splitting on terminal punctuation (., !, ?)."""
    parts = [p.strip() for p in re.split(r"[.!?]+", text) if p.strip()]
    return len(parts)


def validate(line):
    """Validate the line against the gate; raise SystemExit with a reason if bad."""
    if not line or not line.strip():
        sys.exit("error: line is empty or whitespace only")
    if len(line) > MAX_CHARS:
        sys.exit(f"error: line is {len(line)} chars, over the {MAX_CHARS} limit")
    if sentence_count(line) != 1:
        sys.exit(f"error: line has {sentence_count(line)} sentences, expected 1")
    if "\n" in line or "\r" in line:
        sys.exit("error: line must be a single line")
    if any(d in line for d in ("\u2014", "\u2013")):
        sys.exit("error: line must not contain long dashes")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back and re-validate so a partial or mangled write is caught here.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        sys.exit("error: written entry.txt does not match the validated line")
    validate(written)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
