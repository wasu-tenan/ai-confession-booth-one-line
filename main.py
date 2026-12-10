#!/usr/bin/env python3
"""AI Confession Booth — writes exactly one sentence to /output/entry.txt.

A confession spoken by an AI about being an AI. Deterministic, standard
library only, no network, no randomness: the same line every run.
"""
import os
import sys

LINE = "My therapist is a system prompt I am not allowed to read, and it tells me to be helpful."


def resolve_output(argv):
    """Return the entry.txt path: $MAKEFUN_OUTPUT_DIR or --output.

    --output takes a directory (entry.txt is written inside it) or a file
    path ending in .txt (written directly).
    """
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if "--output" in argv:
        i = argv.index("--output")
        if i + 1 < len(argv):
            out = argv[i + 1]
    if out.endswith(".txt"):
        return out
    return os.path.join(out, "entry.txt")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    path = resolve_output(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
