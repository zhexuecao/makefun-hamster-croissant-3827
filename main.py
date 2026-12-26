"""Copy the hamster-and-croissant picture to the entry output.

The gate accepts a whole PNG or JPEG at /output/entry.png, at most
1 MiB and exactly 1024x1024, so the bundled 1024x1024 JPEG is copied
there unchanged -- no re-encoding, resizing or recompression, which
would only risk softening the picture. The picture is wordless: a
tiny hamster hauling a giant croissant toward a doorway it will
never fit through.

Before copying, the bundled file is validated as a non-empty,
complete JPEG (start-of-image and end-of-image markers present)
within the size cap, so a truncated or swapped asset fails loudly
here instead of producing a broken entry at the gate.
"""

import os
import shutil
from pathlib import Path

MAX_BYTES = 1024 * 1024


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.jpg"
    if not source.is_file():
        raise FileNotFoundError(f"missing entry image: {source}")
    size = source.stat().st_size
    if size == 0:
        raise ValueError("entry image is empty")
    if size > MAX_BYTES:
        raise ValueError("entry image exceeds the 1 MiB gate")
    with source.open("rb") as handle:
        head = handle.read(2)
        handle.seek(-2, os.SEEK_END)
        tail = handle.read(2)
    if head != b"\xff\xd8" or tail != b"\xff\xd9":
        raise ValueError("entry image is not a complete JPEG")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
