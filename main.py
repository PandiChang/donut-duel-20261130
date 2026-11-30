"""make.fun Donut Duel entry: "Brioche Donuts — 1 kg high-protein flour".

The entry is a program that writes one recipe text to the output directory
as entry.txt. The repository holds the finished recipe in entry.txt (993
characters, inside the 1–1000 character gate). This program simply copies
those bytes to the output location, so both graded runs write byte-identical
files and no network is needed.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    shutil.copyfile(SOURCE, target)
    # Integrity guard: the graded file must be exactly the held recipe, so
    # refuse to leave a truncated or partial copy behind.
    if os.path.getsize(target) != os.path.getsize(SOURCE):
        raise IOError("copied recipe does not match the repository recipe")


if __name__ == "__main__":
    main()
