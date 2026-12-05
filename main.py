#!/usr/bin/env python3
"""The Router's Alibi — one-line entry for make.fun.

Writes the single competition line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: exactly one line, 1-140 characters, no trailing newline.
"""
import os
import sys

LINE = "I saw you click Join on the 9am interview, waited until your boss said your name, then dropped you for the microwave's 2.4GHz affair."


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("gate failed: entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(LINE) <= 140):
        print(f"gate failed: entry is {len(LINE)} chars, must be 1-140", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "rb") as f:
        if f.read() != LINE.encode("utf-8"):
            print("gate failed: entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
