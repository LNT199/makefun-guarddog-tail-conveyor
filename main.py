"""Guard dog tail conveyor entry.

Copies the bundled entry image to /output/entry.png so it can be
picked up as the submitted artifact.
"""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.jpg"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    size = destination.stat().st_size
    print(f"wrote {destination} ({size} bytes)")


if __name__ == "__main__":
    main()
