#!/usr/bin/env python3
"""Technically True: The Late Excuse Open.

Writes one late excuse, at most 180 characters, built on a statement that
is literally true, to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default
``/output/entry.txt``).

The excuse leans on Earth's orbital motion: the planet travels around the
Sun at about 29.78 km/s, so in any single hour every person on it covers
roughly 29.78 * 3600 = 107,208 km of orbital path. Rounding that to
"roughly 107,000 kilometers" keeps the claim honest for any speaker,
anywhere, with no special circumstances required.

Python standard library only. No network, no randomness: the output is
fully deterministic, so repeated runs produce byte-identical files.
"""

import os
import sys

# The entry: 123 characters, inside the 1-180 gate. A plain apology, then
# the verifiable six-figure distance everyone on Earth covered in the last
# hour, then the concession that it still was not enough to arrive on time.
LINE = (
    "Sorry I'm late. In the last hour alone I traveled roughly 107,000 "
    "kilometers around the Sun — and I still missed the start."
)

MAX_CHARS = 180


def validate(line: str) -> None:
    """Enforce the gate: 1-180 chars, single line, non-blank, unpadded.

    Also rejects control / non-printable characters (tabs, NUL, DEL,
    zero-width marks, ...): they could smuggle invisible padding past
    the length check or break downstream plain-text rendering, and a
    one-line excuse has no legitimate use for them. Ordinary spaces
    are the only whitespace allowed inside the line.
    """
    if not line or not line.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(line) != len(line.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    bad = [ch for ch in line if ch != " " and not ch.isprintable()]
    if bad:
        codes = ", ".join(f"U+{ord(ch):04X}" for ch in bad)
        raise ValueError(f"entry contains control/non-printable characters: {codes}")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Post-write self-check: read the file back and re-validate it, so a
    # truncated or corrupted write fails loudly instead of passing the
    # gate silently.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != LINE + "\n":
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    validate(written.rstrip("\n"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
