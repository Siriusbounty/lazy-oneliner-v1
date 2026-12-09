#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — Sirius entry.

Writes one line about being lazy to /output/entry.txt.

The joke, in one idea: the to-do list gets so bored waiting for its lazy
owner that it starts doing itself — and the twist is the role reversal:
the only item left on the list is the owner himself, filed under
"lost cause". The list is the worker; the human is the unfinished chore.
"""

LINE = (
    "My to-do list got so bored waiting for me it started doing itself "
    "\u2014 now the only item left on it is me, filed under 'lost cause.'"
)


def self_check(line):
    """Reproduce the sealed gate locally: 1-200 chars, one line, not blank."""
    assert isinstance(line, str) and line.strip(), "empty line"
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and "\r" not in line
    assert line.encode("utf-8"), "not UTF-8"
    return len(line)


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    import os

    # Gate self-check: the sealed scorer wants 1-200 chars, one line.
    self_check(LINE)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    import sys

    raise SystemExit(main(sys.argv))
