"""Copy the entry image to the grader output directory.

Reads entry.png from the repository root and writes it to
/output/entry.png, creating the output directory when needed.
Standard library only.
"""

import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise SystemExit("entry.png not found next to main.py")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    # Confirm the copy is complete before the grader reads it.
    if target.stat().st_size != source.stat().st_size:
        raise SystemExit("copy incomplete: size mismatch")
    # Also confirm the bytes are identical, not just the size.
    if target.read_bytes() != source.read_bytes():
        raise SystemExit("copy incomplete: content mismatch")


if __name__ == "__main__":
    main()
