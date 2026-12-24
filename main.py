"""Hand in the napping-grandpa picture: copy entry.jpg out.

The image model made the scene; this program checks the JPEG is whole
and inside the gate's caps, then writes it to /output/entry.png.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
MAX_BYTES = 1024 * 1024


def main() -> None:
    source = HERE / "entry.jpg"
    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.jpg is {len(data)} bytes, over the 1 MiB cap")
    if not (data[:3] == b"\xff\xd8\xff" and data[-2:] == b"\xff\xd9"):
        raise SystemExit("entry.jpg is not a whole JPEG")
    # Same bytes on both grader runs: a plain copy, nothing generated.
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, OUT / "entry.png")
    print(f"shhh, handed in: {OUT / 'entry.png'} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
