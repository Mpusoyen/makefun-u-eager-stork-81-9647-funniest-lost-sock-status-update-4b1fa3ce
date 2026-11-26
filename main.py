#!/usr/bin/env python3
"""Writes the lost sock's 47-day dryer status update to entry.txt."""

import os

LINE = "Status update: I've lived behind the dryer for 47 days. The lint here is lovely. Please stop telling people I ran away."

def resolve_output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")

def main():
    path = resolve_output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
