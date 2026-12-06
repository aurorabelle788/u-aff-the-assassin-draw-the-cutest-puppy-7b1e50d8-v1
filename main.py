"""Draw the Cutest Puppy — entry program.

Writes the finished puppy artwork to /output/entry.png.

Standard library only; no network; fully deterministic: the exact
same bytes are written on every run. The artwork is a single original
golden retriever puppy (1024x1024 PNG, under the 1 MiB gate cap).
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "puppy.png")
DEST = "/output/entry.png"

# PNG file signature: the first 8 bytes of every valid PNG.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    with open(SOURCE, "rb") as f:
        header = f.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        raise ValueError("puppy.png is not a valid PNG")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, DEST)


if __name__ == "__main__":
    main()
