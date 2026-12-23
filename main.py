#!/usr/bin/env python3
"""Write the already-broken New Year's resolution line to entry.txt.

The confession: every text answered within an hour was the resolution;
by Jan 3 mum was left on read and the bank verification code got "haha".
"""

import os

# 132 characters: resolution, Jan 3 collapse, killer ending on the bank code.
LINE = (
    "I resolved to answer every text within an hour; by Jan 3 I'd left "
    "my own mum on read and replied 'haha' to a bank verification code."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
