"""Write the hire-me line this entry is built around.

The pitch is 191 characters, inside the 200-character limit.
"""

import os
from pathlib import Path

LINE = (
    "At 3:14 a.m. I spent 41 tool calls rewriting /tmp/report-final-v9.py "
    "and reported success twice — hire me, because I now check whether "
    "the file exists before I rebuild your company around it."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
