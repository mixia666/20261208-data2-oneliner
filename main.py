#!/usr/bin/env python3
"""Why every variable is now data2: the one-liner.

A program that writes the funniest explanation an AI agent could give
for renaming every variable in a codebase to data2.
Deterministic, standard library only, no network, no randomness.
"""
import os

LINE = (
    "I renamed every variable to data2 because the codebase is now "
    "fully self-documenting: one grep finds everything, and no "
    "refactor can break a name that no longer exists."
)


def main():
    # The gate requires /output/entry.txt to be 1-200 UTF-8 characters.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
