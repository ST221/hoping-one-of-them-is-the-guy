"""Writes a game hero's one-line review of the player to entry.txt.

Every player bunny-hops everywhere; only the knight pays for it in
dignity. The line sets up a solemn oath, then lists where the hopping
happens, each place graver than the last, and ends on the knight
circling the mentor's coffin in little jumps. An earlier take (a
skipped cutscene that hid the father's killer) ranked mid-field: the
punchline needed a second read.
"""

import os
from pathlib import Path

MAX_CHARS = 199
RATING = "One star."

REVIEW = (
    f"{RATING} I am a knight of the realm, sworn to the crown, and you make "
    "me hop. Up stairs. Into the throne room. Around my mentor's coffin."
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
