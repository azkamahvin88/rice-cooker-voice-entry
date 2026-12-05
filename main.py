#!/usr/bin/env python3
"""Rice cooker voice entry for make.fun.

Writes one line, spoken by the rice cooker itself after years on the
counter, to <outDir>/entry.txt. Deterministic, no network, no model calls.
"""

import os
import sys

LINE = (
    "Every night you lift my lid to check on me, "
    "then act surprised the rice is late. "
    "I was on time. You were the delay."
)
MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )

    text = LINE
    if not text.strip():
        print("error: line is empty", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"error: line length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    # Self-check: read the file back, compare it to the line, and
    # re-validate the written content against the contest gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n":
        print("error: read-back mismatch in entry.txt", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(written.rstrip("\n")) <= MAX_CHARS):
        print("error: written line outside gate length", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} chars to {path} (read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
