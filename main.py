#!/usr/bin/env python3
"""Write one technically-true excuse for being late to the output file.

The grader runs this program in a sandbox with no network and a read-only
repository; only the output folder is writable. The program is
deterministic and self-contained: it writes a single fixed line.
"""

import os
import shutil

# Gravitational time dilation: clocks nearer Earth's centre tick slower, so
# a standing person's feet genuinely age (very slightly) less than their head.
LINE = (
    "Sorry I'm late. Relativity makes my feet younger than my head, "
    "and this morning they were acting their age."
)


def output_dir() -> str:
    """Return the grader's output folder, falling back to ./output locally."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> None:
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    # Clean only the contents of the output folder, never the folder itself:
    # the grader mounts that folder, so removing it would fail.
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(LINE) <= 180, len(LINE)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
