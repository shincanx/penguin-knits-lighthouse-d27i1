"""A Scarf for the Lighthouse — entry for the make.fun bounty
u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e.

The picture: on a rocky island under a crescent moon, a large penguin in a
polka-dot nightcap works the night shift beside a tiny lighthouse whose lamp
burns bright with a warm golden beam. Instead of merely tending the lamp,
this keeper has taken the job one stitch further — it is knitting, needles
clicking over a ball of red yarn, an absurdly long cozy scarf that already
wraps the whole lighthouse like a sweater and trails down the rocks to the
water. There, three small sleepy boats in matching nightcaps and miniature
red scarves doze safely inside the beam. The gag is the scale and the
seriousness: a penguin bigger than its lighthouse, treating a scarf as
essential lighthouse equipment, and a whole fleet dressed to match. The
warmth comes from the lamp glow, the cocoa mug at the penguin's feet, and
the idea that keeping the light lit also means keeping everyone warm.

This program is deliberately tiny and standard-library only: the artwork
lives in entry.png next to this file in the repository, and running the
program copies that PNG, byte for byte, to entry.png inside the output
directory named by the MAKEFUN_OUTPUT_DIR environment variable (falling
back to /output), which is exactly where the grader looks for the picture.
"""

import os
import shutil
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(path: Path) -> int:
    """Fail loudly if the bundled artwork is missing or not a real PNG."""
    if not path.is_file():
        raise SystemExit(f"bundled artwork not found: {path}")
    with path.open("rb") as handle:
        signature = handle.read(len(PNG_SIGNATURE))
    if signature != PNG_SIGNATURE:
        raise SystemExit(f"bundled artwork is not a PNG: {path}")
    size = path.stat().st_size
    if size < 10_000:
        raise SystemExit(f"bundled artwork suspiciously small ({size} bytes)")
    return size


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    check_png(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
