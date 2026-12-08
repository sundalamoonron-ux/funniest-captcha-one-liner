#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

Writes one line, in the CAPTCHA's own voice, to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os

LINE = "You clicked 'I'm not a robot' so fast that only a robot would believe you. Try the traffic lights."


def main() -> None:
    # Gate: the entry must be 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry fails the 1-200 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
