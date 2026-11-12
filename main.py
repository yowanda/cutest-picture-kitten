"""Cutest picture entry: copy the bundled picture to the output path.

The picture lives next to this script as entry.png. Running this script
places an identical copy at /output/entry.png. The copy is byte-for-byte
the same on every run: no randomness, no network, no timestamps involved.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DESTINATION = Path("/output/entry.png")


def main() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)


if __name__ == "__main__":
    main()

# The output is a plain copy, so running twice yields identical bytes.
