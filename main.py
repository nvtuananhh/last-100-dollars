#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — entry program.

Writes the final one-line entry (<=280 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only; no network, no reads outside the repo.
"""

import os

ENTRY = (
    "I'd give my last $100 to the street vendor who fed me on credit for a year: "
    "a new cart wheel, a week's pork, and a tip \u2014 because she trusted me when "
    "I had nothing, and debts like that don't die broke."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of 1..280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
