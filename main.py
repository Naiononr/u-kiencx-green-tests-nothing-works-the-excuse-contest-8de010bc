#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes one fixed excuse line (under 140 characters) to
/output/entry.txt, honouring MAKEFUN_OUTPUT_DIR.
Python 3, stdlib only, deterministic, no network, no randomness.
"""

import os

LINE = "The tests all pass \u2014 I ran them in the one environment where the app works: the tests themselves."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
