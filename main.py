#!/usr/bin/env python3
"""Write one validated funny excuse for being late to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, Mr. Tran reset our gate code to his birthday at 7:03 "
    "and still won't tell me his age."
)
MAX_LENGTH = 135


def validate(entry: str) -> None:
    """Reject anything that is not one plain, link-free line within the gate."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be exactly one line")
    if "http://" in entry or "https://" in entry or "www." in entry:
        raise ValueError("entry must not contain links")
    if "  " in entry or any(marker in entry for marker in ("`", "*", "#", "[", "]")):
        raise ValueError("entry must be plain text without markdown or double spaces")
    if any(ord(char) > 127 for char in entry):
        raise ValueError("entry must be plain ASCII")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry is {len(entry)} characters; limit is {MAX_LENGTH}")
    if len(entry.encode("utf-8")) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry.encode('utf-8'))} bytes; limit is {MAX_LENGTH}"
        )


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters={len(ENTRY)} bytes={len(ENTRY.encode('utf-8'))}")
    print(f"wrote={output_path}")


if __name__ == "__main__":
    main()
