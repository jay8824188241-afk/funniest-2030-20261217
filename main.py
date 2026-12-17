#!/usr/bin/env python3
"""Write one wholesome, plausible prediction for the world in 2030.

The line is kept as small data rather than buried in output code, so the
gate checks below can inspect exactly what will be written.
"""

from dataclasses import dataclass
from pathlib import Path
import sys


@dataclass(frozen=True)
class Prediction:
    year: int
    scene: str
    twist: str

    def render(self) -> str:
        return f"In {self.year}, {self.scene} — {self.twist}."


# Revised line: the two grocery bags give the scene a picture, and the
# shorter twist lands faster when read aloud.
ENTRY = Prediction(
    year=2030,
    scene="the self-driving bus will wait for Grandma and her two grocery bags",
    twist="even the algorithm will know better than to rush her",
).render()

MIN_CHARS = 1
MAX_CHARS = 160
DEFAULT_DESTINATION = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Fail loudly instead of writing an entry the gate would reject."""
    problems: list[str] = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(f"length {len(text)} is outside {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        problems.append("entry is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry is not a single line")
    if "  " in text:
        problems.append("entry contains a double space")
    if "2030" not in text:
        problems.append("entry never mentions 2030")
    if problems:
        raise ValueError("; ".join(problems))


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else DEFAULT_DESTINATION
    check_gate(ENTRY)
    destination.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the one line being judged.
    destination.write_text(ENTRY, encoding="utf-8", newline="")
    print(f"wrote {len(ENTRY)} characters to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
