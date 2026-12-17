import os
import sys
from pathlib import Path

TEXT = (
    "Six a.m., the jar on the windowsill is the colour of a walnut. "
    "100g coarse coffee, 600g cold water, 16h, strained twice through paper, "
    "diluted 1:2. The second filter is the secret."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    dest = Path(out_dir)
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
