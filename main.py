"""Taste of Home: One Line, One Trick.

Writes the single home recipe line to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = (
    "Mum's beef rendang tastes like home because she won't serve it "
    "the day she makes it: overnight the glossy brick-red coconut oil "
    "soaks back in and the spices stop arguing."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
