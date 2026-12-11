"""Write the houseplant's note to the person who forgot to water it.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one line of 109 characters to <output>/entry.txt with no
trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "No rush. I will just keep photosynthesizing your apologies while my "
    "leaves file their resignation one by one."
)

# The sealed gate accepts 1 to 200 characters. Fail loudly here rather
# than shipping a line the gate would refuse. The line is 109 characters:
# polite on the surface, cutting underneath, one concrete plant detail.
if not 1 <= len(LINE) <= 200:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-200")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
