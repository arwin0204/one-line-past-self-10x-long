#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning the entrant
wishes they could send back to themselves moments before that one trade.

The line is fixed and deterministic: no input, no network, no randomness,
no environment secrets. The grader runs this program twice and compares
the two outputs byte for byte, so the output must be identical every run.
"""

import os
from pathlib import Path

# The line. 129 characters, one line, addressed to the past self moments
# before a specific trade: a 10x long opened late at night that gets
# liquidated before breakfast. Specific, sharp, and painfully true --
# the kind of message that would actually have stopped the trade.
LINE = (
    "Hey, it's you from tomorrow: that 10x long you're about to open "
    "gets liquidated before breakfast \u2014 close the app and go to sleep."
)


def main() -> None:
    # Self-check against the gate before writing: the sealed scorer
    # requires 1 to 280 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 280, "line out of gate range"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be exactly one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
