#!/usr/bin/env python3
"""Write the one-star Earth review entry to entry.txt in the output dir."""
import os
from pathlib import Path

ENTRY = (
    "Checked in for the ocean view, but the complimentary ocean "
    "is undrinkable, the staff charge extra for it in bottles, and the "
    "sun leaves every evening without notice. One star; the locals call "
    "this a resort, I call it a planet with good marketing."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
