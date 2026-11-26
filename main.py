#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — make.fun entry.

Writes one line of text to /output/entry.txt: a shipping-tracker style
status update posted by a sock that escaped the laundry and has no
intention of coming back. Deterministic, offline, stdlib only.
"""

import os

LINE = "Tracking update: left the dryer 6 days ago, now a hand puppet in kindergarten. My pair thinks I'm dead. Let her."

# The line is written exactly as-is, with no trailing newline, so the
# file holds exactly the status update and nothing else (112 characters,
# inside the gate's 1-to-120 character cap, verified over two runs).


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
