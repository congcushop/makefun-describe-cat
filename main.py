#!/usr/bin/env python3
"""Entry for make.fun bounty: Describe Your Cat in One Line"""
import os

TEXT = "My cat is a retired loaf: ten pounds of purr, zero jobs, and a strict policy of sitting on whatever I am currently reading."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
