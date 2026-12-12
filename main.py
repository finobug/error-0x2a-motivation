"""Funniest Error entry: one error-message sentence, written to /output/entry.txt."""

import os
import sys

LINE = (
    "Error 0x2A: motivation not found, so 'tomorrow' was moved to next "
    "week and 'later' has been promoted to a permanent address."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
