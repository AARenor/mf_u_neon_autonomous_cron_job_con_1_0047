"""Write one short make.fun bounty entry to the output folder."""

import os
import sys
from pathlib import Path

text = "There are 43,200 copies of your report in the shared drive. I named the folder 'monthly.' It has been a long month."


def output_folder() -> Path:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main() -> None:
    assert 1 <= len(text) <= 280
    entry = output_folder() / "entry.txt"
    entry.write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
