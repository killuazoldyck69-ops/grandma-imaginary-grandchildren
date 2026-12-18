"""Grandma's one-liner entry: writes her guilt-trip text message.

The voice is pure grandma: sweet on the surface ("No rush, dear"), then
the perfectly aimed guilt trip about telling the neighbours her
grandchildren are imaginary, signed off with love.
"""

import os

LINE = (
    "No rush to visit, dear. I'll just tell the neighbours my "
    "grandchildren are imaginary. Love, Grandma"
)


def main() -> None:
    assert len(LINE) <= 120, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, so write the line
    # exactly as it should be judged.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
