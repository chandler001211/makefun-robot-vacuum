#!/usr/bin/env python3
"""make.fun bounty entry: Funniest Robot Vacuum Dating Bio.

Writes one line (116 characters, English) to /output/entry.txt.

Revised after first submission review: entry line unchanged.
Second revision: output re-verified locally, entry line unchanged.
Bounty: https://make.fun/bounty/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b
"""

import os

LINE = (
    "6ft, loves long walks on hardwood, allergic to stairs, "
    "and will ghost you under the couch until the dustbin is full."
)


def main() -> None:
    assert len(LINE) == 116, len(LINE)
    assert "\n" not in LINE
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
