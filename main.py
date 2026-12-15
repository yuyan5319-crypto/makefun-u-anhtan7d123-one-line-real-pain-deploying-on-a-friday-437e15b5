#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Writes a single original funny line (<=140 characters) to entry.txt
in the output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import re

LINE = (
    "I deployed on Friday, so my weekend is now a hostage "
    "negotiation with a database named final_v2_REAL."
)


def check(line):
    """Validate the gate contract before writing anything."""
    assert line.strip(), "line must not be only white space"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 140, f"line is {len(line)} characters, cap is 140"
    # Count sentence-ending punctuation only when followed by space or end,
    # so dots inside names like final_v2_REAL or domains never miscount.
    endings = re.findall(r"[.!?](?:\s|$)", line)
    assert len(endings) == 1, f"expected one sentence, found {len(endings)}"
    # Topic guard: the joke must stay on Friday deploying, per the brief.
    lowered = line.lower()
    assert "friday" in lowered and "deploy" in lowered, "line must mention Friday deploying"


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read back and verify exactly what landed on disk.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "read-back does not match the intended line"
    check(written)


if __name__ == "__main__":
    main()
