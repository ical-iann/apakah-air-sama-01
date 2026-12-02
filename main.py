#!/usr/bin/env python3
"""One-line answer: is all water the same? Writes entry to /output/entry.txt."""
import os

LINE = "Tidak \u2014 air di gelas diminum, air di mata ditahan, air di laut ditakuti; rumus kimianya sama, nasibnya yang beda-beda."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
