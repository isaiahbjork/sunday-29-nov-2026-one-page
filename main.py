"""Entry program: write the page for Sunday 29 November 2026 to /output/entry.png.

The picture is entry.png beside this file. build.py draws it (see README); this
program only copies its bytes, so both runs write the same file. Standard
library only, no network.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(OUT_DIR, "entry.png")

MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_MAGIC):
        print("main.py: entry.png is not a PNG", file=sys.stderr)
    if len(data) > MAX_BYTES:
        print(f"main.py: entry.png is {len(data)} bytes, over the 1 MiB cap", file=sys.stderr)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(TARGET, "wb") as handle:
        handle.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
