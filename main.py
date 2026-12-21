"""Writes one text a dad sends back to his kid to entry.txt.

The kid's tuition bill has come in. Dad tells the kid not to worry
about it, which is what every dad says, then insists it cost him
nothing: he and mom were done with the boat anyway. The guilt trip
lands in the last word, and nothing before it gives the ending away.
"""

import os
from pathlib import Path

MAX_CHARS = 160

LINE = (
    "Got your tuition bill. Don't worry about it. "
    "Your mother and I were done with the boat anyway."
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
