"""Copy the bundled entry image to the expected output location.

The image bytes are copied unchanged: entry.jpg beside this file becomes
/output/entry.png, or ./entry.png when /output is not writable.
"""

import shutil
import sys
from pathlib import Path


def main() -> int:
    src = Path(__file__).resolve().parent / "entry.jpg"
    if not src.is_file():
        print(f"missing source image: {src}", file=sys.stderr)
        return 1
    candidates = [Path("/output/entry.png"), Path.cwd() / "entry.png"]
    last_error: OSError | None = None
    for dst in candidates:
        try:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        except OSError as exc:
            last_error = exc
            continue
        if dst.stat().st_size != src.stat().st_size:
            print(f"size mismatch copying to {dst}", file=sys.stderr)
            return 1
        return 0
    print(f"could not write entry.png: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
