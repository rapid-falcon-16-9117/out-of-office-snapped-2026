#!/usr/bin/env python3
"""Out-of-office auto-reply entry for make.fun.

Writes the competition entry line to entry.txt inside the output
directory given by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "Thank you for your message. I am out of the office, having answered "
    "'are you alive' 6,204 times. Answer 6,205: not anymore."
)


def resolve_output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    length = len(ENTRY_LINE)
    print(f"Entry length: {length} characters")
    assert 1 <= length <= 160, f"entry must be 1-160 characters, got {length}"
    target = resolve_output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry_path = target / "entry.txt"
    entry_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    print(f"Wrote entry to {entry_path}")


if __name__ == "__main__":
    main()
