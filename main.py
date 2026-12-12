"""Funniest Error Message: one sentence, error code 0x2A, real life."""
import os
import sys

LINE = "Error 0x2A: motivation not found, so 'tomorrow' was moved to next week and 'later' has been promoted to a permanent address."
OUT = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(LINE)
