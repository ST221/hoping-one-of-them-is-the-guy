"""Writes a game hero's one-line review of the player to entry.txt.

The hero's father named his killer with his last breath, in a cutscene
the player skipped. Forty hours into the revenge quest, the hero still
does not know who to avenge, and reviews the player accordingly.
"""

import os
from pathlib import Path

MAX_CHARS = 199
RATING = "One star."

REVIEW = (
    f"{RATING} My father's dying words named his killer, and you mashed B to "
    "skip them. Forty hours later I'm still stabbing whoever you point at, "
    "hoping one of them is the guy."
)


def problems(review: str) -> list[str]:
    """Lists what is wrong with a review; empty means it may be entered."""
    found = []
    if not review.strip():
        found.append("the review is empty")
    if len(review) > MAX_CHARS:
        found.append(f"{len(review)} characters, limit {MAX_CHARS}")
    if not review.startswith(RATING):
        found.append("a review opens with its rating")
    if len(review.splitlines()) != 1:
        found.append("the review must be one line")
    return found


def main() -> None:
    found = problems(REVIEW)
    if found:
        raise SystemExit("review refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
