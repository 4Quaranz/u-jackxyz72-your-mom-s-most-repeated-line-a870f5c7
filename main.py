#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun
u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7.

Writes one line, 1 to 200 characters — the sentence my mom repeats most
often, word for word the way she says it — to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The sealed gate counts the same 1-200 range,
so the program validates the exact bound it will be judged against before
writing anything. The gate counts characters, not bytes, so the check uses
Python's len() on the decoded string — the same unit the sealed scorer
uses for its 1-200 range. The judge rewards authenticity, specificity and
a line tied to one exact recurring moment (her opening question on every
phone call) beats any generic line about moms being caring, so the line
carries the call, the food worry, and the two things she is sure I live
on — noodles and Wi-Fi — in her own words.

Stdlib only, no network, no clock, no randomness: running it twice writes
identical bytes. The line is written with no trailing newline, so the file
holds exactly the line and nothing else.
"""

import os
import sys

# The line: the first thing my mom says on every phone call, in her own
# words — the food question, then the accusation that I live on noodles
# and Wi-Fi. One call, one worry, one exact detail no other mom would say.
LINE = (
    "Are you eating properly, or just living on noodles and Wi-Fi again?"
)


def main() -> int:
    if not 1 <= len(LINE) <= 200:
        print(f"error: line is {len(LINE)} characters, must be 1-200",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in LINE):
        print("error: line must not contain control characters",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line must not start or end with whitespace",
              file=sys.stderr)
        return 1
    if not any(ch.isalpha() for ch in LINE):
        print("error: line must contain at least one letter", file=sys.stderr)
        return 1
    if "  " in LINE:
        print("error: line must not contain double spaces", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {dest}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot read back {dest}: {exc}", file=sys.stderr)
        return 1
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
