#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest.

program/v1 gate: UTF-8 text of 1 to 160 characters written to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only, no network.

Voice: honest, specific, petty — left on time, locked the keys inside,
then spent twenty minutes negotiating with a window that doesn't
negotiate. Punchline last.
"""

import os

LINE = (
    "I left on time, locked my keys inside, then spent twenty minutes "
    "negotiating with a window that doesn't negotiate."
)

assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
assert "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
