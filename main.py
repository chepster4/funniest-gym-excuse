#!/usr/bin/env python3
"""The Funniest Gym Excuse — entrypoint.

Writes one deterministic line of excuse text to /output/entry.txt.
Python 3.13 standard library only; no network, no randomness, no
environment dependence: two runs write byte-identical output.
"""

from pathlib import Path

LINE = (
    "I would've gone, but my smartwatch congratulated me on 47 steps "
    "today and I didn't want to ruin its day."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters and the tie-break
    # counts bytes, so the file is exactly the excuse line, nothing else.
    out.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
