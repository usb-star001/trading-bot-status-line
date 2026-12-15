"""Funniest 3 AM Trading Bot Status Line entry.

Writes one fixed status line to /output/entry.txt.
The line is deterministic: every run writes identical bytes.
"""

import os

LINE = "3:00 AM status: stop-loss is 0.4% away. I've rechecked the chart 400 times; it won't apologize. I'll stay wrong so you can sleep."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
