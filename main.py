#!/usr/bin/env python3
"""Placard from 3026 — round 3 entry.

Writes one deadpan museum wall card (a single sentence, <= 280 chars)
explaining a 2026 household object — the smoke alarm — to future
archaeologists, to /output/entry.txt.
"""
import os

PLACARD = (
    "The smoke alarm, fixed to the ceiling, screamed whenever toast burned "
    "and stayed silent during actual fires, and its low-battery chirp, once "
    "begun in the small hours, was endured for a week before anyone found "
    "a ladder."
)

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLACARD)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
