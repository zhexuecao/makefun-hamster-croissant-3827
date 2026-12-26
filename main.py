"""Copy the hamster-and-croissant picture to the entry output.

The gate accepts a whole PNG or JPEG at /output/entry.png, at most
1 MiB and exactly 1024x1024, so the bundled 1024x1024 JPEG is copied
there unchanged. The picture is wordless: a tiny hamster hauling a
giant croissant toward a doorway it will never fit through.
"""

import os
import shutil
from pathlib import Path

MAX_BYTES = 1024 * 1024


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.jpg"
    if not source.is_file():
        raise FileNotFoundError(f"missing entry image: {source}")
    if source.stat().st_size > MAX_BYTES:
        raise ValueError("entry image exceeds the 1 MiB gate")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
