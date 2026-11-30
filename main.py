#!/usr/bin/env python3
"""One-line robot vacuum dating bio for make.fun.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (or the current
working directory when the variable is unset or empty). Python 3 stdlib
only, no network, no reads outside the repo. Deterministic: the same
bytes on every run.
"""

import os

LINE = "I may be bad with directions, but I always find my way back to you. And to my charger."
MAX_BYTES = 160


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    assert len(LINE.encode("utf-8")) <= MAX_BYTES, "entry line exceeds 160-byte gate limit"
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)

    with open(path, "rb") as handle:
        assert handle.read() == LINE.encode("utf-8")


if __name__ == "__main__":
    main()
