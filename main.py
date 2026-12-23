#!/usr/bin/env python3
"""Write the one-line cheeseburger recipe to /output/entry.txt.

The competition asks for exactly one line of 1-160 characters: the best
McDonald's-style cheeseburger recipe. The line names the bun, patty and
cheese, keeps every classic component (soft sesame bun, thin beef patty,
American cheese, pickles, diced onion, ketchup, mustard) and nothing
that breaks the resemblance, and carries the technique in its verbs:
toast, smash, crisp, melt, press.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for local tests;
by default the entry is written to /output/entry.txt.

The line measures 158 characters, inside the 160-character gate; the
exact length is pinned by assertion below so any future edit that
changes the wording fails loudly instead of drifting over the limit.
"""

import os
from pathlib import Path

MESSAGE = (
    "Toast a soft sesame bun, smash a thin salted beef patty till edges "
    "crisp, melt American cheese on top, add pickles, diced onion, "
    "ketchup, mustard; press shut."
)


def main() -> None:
    assert "\n" not in MESSAGE, "entry must be a single line"
    assert len(MESSAGE) == 158, f"expected exactly 158 chars, got {len(MESSAGE)}"
    assert 1 <= len(MESSAGE) <= 160, f"length {len(MESSAGE)} outside 1-160"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    print(f"wrote {len(MESSAGE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
