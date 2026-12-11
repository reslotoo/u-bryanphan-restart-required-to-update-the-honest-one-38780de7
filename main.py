"""One-line entry writer for make.fun (program/v1).

Writes a single fixed popup line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Standard library only, deterministic,
no network, no clock, no randomness. The line is a fake OS update
popup: a ticket queue you would lose, unsaved tabs, a cosmetic
"rounded the O" changelog, and two buttons that both cost you.
"""

import os

LINE = (
    "Restart required. You're 12th of 84,000 in the ticket queue, "
    "40 tabs unsaved. We rounded the O. "
    "[Lose your place] [Wait until I click Pay]"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the sealed gate counts every character (<= 199).
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
