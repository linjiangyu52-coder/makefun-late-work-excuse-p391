"""Entry for "One Line: The Funniest Excuse for Being Late to Work".

The whole program does one thing: it writes a single excuse, short
enough to say out loud to a manager, to /output/entry.txt. The joke
is a politeness standoff -- the bus will not move for the duck, the
duck will not move for the bus, and good manners do the rest.
"""

import os
from pathlib import Path

# Kept under the competition's 140-character cap, newline included.
EXCUSE = (
    "Sorry I'm late: our bus stopped for a duck, the duck stopped "
    "for the bus, and neither would break the politeness deadlock."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) + 1 > MAX_CHARS:  # +1 for the trailing newline
        raise ValueError(f"excuse is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + os.linesep, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
