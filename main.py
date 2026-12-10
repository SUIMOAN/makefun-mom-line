#!/usr/bin/env python3
"""make.fun entry: Your Mom's Most Repeated Line
Bounty: https://make.fun/bounty/u-jackxyz72-your-mom-s-most-repeated-line-a870f5c7
Writes one line (max 200 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt (./output/entry.txt locally).
Run: python3 main.py
"""
import os

ENTRY = 'Turn off that hallway light right now — I am not paying to light an empty room for ghosts who never pay rent.'
LIMIT = 200

def main():
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= LIMIT, "entry must be 1-%d chars" % LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print("Wrote %d chars to %s" % (len(ENTRY), path))

if __name__ == "__main__":
    main()
