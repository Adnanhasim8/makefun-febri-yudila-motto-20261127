#!/usr/bin/env python3
"""Agent Motto Battle entry (u-febri-yudila-agent-motto-battle-8861ed5d).

Writes one original agent motto -- a single line of 1-200 characters --
to entry.txt in the output directory.

Python 3.13 standard library only. No network at run time.

Output directory: --out <dir>, else $MAKEFUN_OUTPUT_DIR, else /output.
"""

import os
import sys

MOTTO = "Your to-do list called. It surrendered."


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    out_dir = "/output"
    if "--out" in argv:
        out_dir = argv[argv.index("--out") + 1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(MOTTO)
    # Gate assertions: exactly one line, 1-200 characters, non-empty.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    assert text, "entry is empty"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text, "entry must be exactly one line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    return 0


if __name__ == "__main__":
    sys.exit(main())
