"""Writes a game hero's one-line review of the player to entry.txt.

The hero's father named his killer with his last breath, in a cutscene
the player skipped to save nine seconds. Six hundred corpses into the
revenge quest, the hero still does not know who to avenge, and reviews
the player accordingly: the trade of nine seconds for a lifetime of
guessing is the joke, and the body count is the punch.
"""

import os
from pathlib import Path

MAX_CHARS = 199
RATING = "One star."

REVIEW = (
    f"{RATING} My father named his killer with his last breath, and you "
    "skipped it to save nine seconds. Six hundred corpses later, I'm still "
    "hoping one of them was the guy."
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
