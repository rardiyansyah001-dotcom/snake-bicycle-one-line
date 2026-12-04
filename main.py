#!/usr/bin/env python3
"""One-line entry for "Sell a Comb to a Bald Man in One Line" (v2).

The line sells a bicycle to a snake. A snake has no legs, a bicycle
needs legs, and the pitch stays dead straight about it: named product,
a price, a reason to buy, and the laugh saved for the last words.
"""

import os

LINE = "Bicycle for a snake, just $49 \u2014 slither faster than ever, legs sold separately."


def main():
    entry = LINE.strip()
    if not 1 <= len(entry) <= 199:
        raise SystemExit(f"entry must be 1-199 chars, got {len(entry)}")
    if "\n" in entry:
        raise SystemExit("entry must be a single line, no line breaks")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    # The grader reads outputs as another user: entry.txt itself must be
    # world-readable. Never chmod the /output directory itself.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
