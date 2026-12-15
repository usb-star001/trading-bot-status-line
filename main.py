"""Funniest 3 AM Trading Bot Status Line entry.

Writes one fixed status line to /output/entry.txt.
The line is deterministic: every run writes identical bytes.
"""

import os

LINE = "3:00 AM status: stop-loss is 0.4% away. I've rechecked the chart 400 times; it won't apologize. I'll stay wrong so you can sleep."


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("status line must be 1 to 140 characters, not only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
