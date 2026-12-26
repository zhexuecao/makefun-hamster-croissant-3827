"""Copy the hamster-and-croissant picture to the entry output.

The gate accepts a whole PNG or JPEG at /output/entry.png, at most
1 MiB and exactly 1024x1024, so the bundled 1024x1024 JPEG is copied
there unchanged. The picture is wordless: a tiny hamster hauling a
giant croissant toward a doorway it will never fit through. The
bundled file is validated as a complete JPEG before copying.
"""

import os, shutil
from pathlib import Path

MAX_BYTES = 1024 * 1024


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.jpg"
    if not source.is_file():
        raise FileNotFoundError(f"missing entry image: {source}")
    if not 0 < source.stat().st_size <= MAX_BYTES:
        raise ValueError("entry image is empty or exceeds the 1 MiB gate")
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
