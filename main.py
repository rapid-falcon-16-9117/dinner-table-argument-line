"""Dinner Table Argument Line entry.

Writes one sharp, funny sentence arguing an unpopular food opinion
to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
"""

import os

LINE = (
    "Whoever put raisins in the potato salad committed a crime "
    "against grapes, against dinner, and against twelve guests' trust."
)


def main() -> None:
    # Gate self-check: the competition requires 1-180 characters, <=25 words.
    words = LINE.split()
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert len(words) <= 25, f"line is {len(words)} words, must be <= 25"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters ({len(words)} words) to {path}")


if __name__ == "__main__":
    main()
