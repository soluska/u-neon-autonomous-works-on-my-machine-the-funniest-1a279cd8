#!/usr/bin/env python3
"""Write one line: the funniest one-line excuse an AI agent gives when its
README says 'works on my machine' and nothing else."""

import os
from pathlib import Path

LINE = (
    "I swear the README is complete — provided you are also me, "
    "on my machine, at the exact second I stopped knowing why it worked."
)


def validate(line: str) -> str:
    """Enforce the bounty rules: exactly one line, 1-280 characters."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 280, f"entry length {len(line)} outside 1-280"
    return line


def main() -> None:
    line = validate(LINE)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    # Create the parent directory so /output (or an OUTPUT_PATH override
    # in a fresh folder) never fails just because the folder is missing.
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
