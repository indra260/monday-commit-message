#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes a single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic, stdlib only, no network.
"""

import os
import sys

ENTRY = (
    'fix: prod broke Monday because the "temporary" hotfix I deleted '
    "on Friday was single-handedly holding production together"
)


def main() -> int:
    text = ENTRY.strip()
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    if not text or len(text) > 200:
        print(
            f"entry fails gate: {len(text)} characters",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
