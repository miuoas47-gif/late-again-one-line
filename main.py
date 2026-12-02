#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one funny line about being late AGAIN to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, no network, no arguments, deterministic.
"""

import os
import stat

LINE = (
    "Sorry I'm late \u2014 the lift stopped at every floor because someone "
    "pressed all the buttons, and I respect that level of commitment."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
