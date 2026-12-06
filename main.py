#!/usr/bin/env python3
"""Quantum One-Liner Sprint.

Writes a single funny line of at most 280 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): one line a
quantum computer would say, about measurement collapsing a qubit's mood.

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 280 characters, not only white space.
"""

import os

ENTRY = (
    "I measured my qubit's mood and ruined it: before I looked it was "
    "fine, after I looked it was a 47-page incident report titled "
    "'observer effect'."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
