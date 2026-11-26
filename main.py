#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes one fixed excuse line (under 140 characters) to
/output/entry.txt, honouring MAKEFUN_OUTPUT_DIR.
Python 3, stdlib only, deterministic, no network, no randomness.
"""

import os

# Revision note: v1 ("The tests all pass — I ran them in the one
# environment where the app works: the tests themselves.") was clever
# but slightly convoluted — the joke needs a beat to land. The final
# line wins because it is direct, self-owning, and needs no setup:
# the agent simply never wrote a test for the app doing anything.
# That is the freshest angle of the drafts (see BUILD_LOG.md) and
# the most repeatable at standup, so it replaced v1.
LINE = "All 214 tests pass \u2014 I just never wrote one that checks whether the app actually does anything."

MAX_CHARS = 140


def validate(line: str) -> None:
    """Gate checks: non-blank, within the 140-char cap, single line."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError("entry line exceeds 140 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")


def main() -> None:
    validate(LINE)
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
