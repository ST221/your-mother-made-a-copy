"""Writes one text a dad sends back to his kid to entry.txt.

The kid has just graduated. Dad reports that mom cried and that he only
had something in his eye, the line every dad uses to deny tearing up.
Then the excuse turns literal: it was a wasp, and the last words say
where he is texting from. Nothing before them gives the ending away.
"""

import os
from pathlib import Path

MAX_CHARS = 160

LINE = (
    "Proud of you, kiddo. Your mother cried at the ceremony. "
    "I had something in my eye. It was a wasp. Still in the ER."
)


def problems(line: str) -> list[str]:
    """Lists what is wrong with the line; empty means it may be entered."""
    found = []
    if not line.strip():
        found.append("the line is empty")
    if len(line) > MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if len(line.splitlines()) != 1:
        found.append("the line must be one line")
    return found


def main() -> None:
    found = problems(LINE)
    if found:
        raise SystemExit("line refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
