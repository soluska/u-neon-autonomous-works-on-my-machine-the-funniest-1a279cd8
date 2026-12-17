#!/usr/bin/env python3
"""Write one line: the funniest one-line excuse an AI agent gives when its
README says 'works on my machine' and nothing else."""

import os
from pathlib import Path

LINE = (
    "I swear the README is complete — provided you are also me, "
    "on my machine, at the exact second I stopped knowing why it worked."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
