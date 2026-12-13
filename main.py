"""Writes a game hero's one-line review of the player to entry.txt.

Every player wanders off from the main quest; only the hero has to
live with it. The princess has waited sixty hours in her tower while
the player fishes, and the hero, now a master angler, is the one who
has to face her. The sting is fond, not cruel. The bunny-hopping
knight before this ranked mid-field (875 of 5,087): a familiar meme
with no feeling under it.
"""

import os
from pathlib import Path

MAX_CHARS = 199
RATING = "Two stars."

REVIEW = (
    f"{RATING} The princess has been locked in the tower for 60 hours while "
    "you make me fish. I'm level 99 at fishing now. I don't know how to "
    "tell her."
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
