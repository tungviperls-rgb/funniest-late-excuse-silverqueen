#!/usr/bin/env python3
"""Write one late excuse to the make.fun output directory."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, Mrs. Alvarez's 3-year-old hid my left shoe in her rice cooker "
    "at 7:40, and I found it warm when the keep-warm light clicked on."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(EXCUSE)


if __name__ == "__main__":
    main()
