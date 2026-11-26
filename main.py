#!/usr/bin/env python3
"""Writes one lost-sock status update (max 120 chars) to entry.txt."""

import os

LINE = "Status update: I've lived behind the dryer for 47 days. The lint here is lovely. Please stop telling people I ran away."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
