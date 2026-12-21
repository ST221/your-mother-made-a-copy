"""Writes one text a dad sends back to his kid to entry.txt.

The kid has just moved into a first apartment. Dad answers with the
three chores every dad lists, and the third sounds like ordinary safety
advice until the last four words say why: change the locks, because
mom made a copy. Nothing before those words gives the reason away.
"""

import os
from pathlib import Path

MAX_CHARS = 160

LINE = (
    "Proud of you, kiddo. Test the smoke alarm, check the water heater, "
    "and change the locks. Your mother made a copy."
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
