#!/usr/bin/env python3
"""Entry program: one Wi-Fi password one-liner for make.fun.

Deterministic and standard-library only. Writes the joke to
/output/entry.txt, or to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set
(useful for local checks).
"""

import os
from pathlib import Path

JOKE = (
    "My landlord set the Wi-Fi password to 'rentisdue.' "
    "Now every login feels like a threat with full bars."
)


def main() -> None:
    # Gate: a single line of 1-140 characters.
    assert "\n" not in JOKE and 1 <= len(JOKE) <= 140
    target_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
