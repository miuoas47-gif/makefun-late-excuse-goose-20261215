#!/usr/bin/env python3
"""Print one excuse for being late, and leave it in the output folder."""

import os

EXCUSE = (
    "Sorry I'm late — a goose claimed the crosswalk, my bus driver got out "
    "to negotiate, lost, and we all had to sit there while it did a slow "
    "victory lap."
)


def main() -> None:
    print(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir):
        out_path = os.path.join(out_dir, "output.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(EXCUSE + "\n")
        os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
