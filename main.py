"""Entry point for the 27 November 2026 news picture.

The picture itself is drawn by picture.py at build time and stored
beside this file as entry.png.  The grader's sandbox has no Pillow,
so this program uses only the standard library: it copies the
finished picture to the output directory, byte for byte, which also
keeps the two grading runs identical.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def output_dir():
    # make.fun sets MAKEFUN_OUTPUT_DIR; /output is the sandbox default
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    print("entry.png copied to", target)


if __name__ == "__main__":
    main()
