#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say: one line to /output/entry.txt."""

import os

LINE = (
    "Six years you measured water with your finger, then blamed me "
    "when it turned to glue. Your finger lied. I just boiled the evidence."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be blank"
    assert 1 <= len(LINE) <= 140, f"entry length {len(LINE)} outside 1-140"

    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
