"""Write the dog's one-line Yelp review to the output directory."""

import os
from pathlib import Path

REVIEW = (
    "★★★★☆ He stepped on my left paw once and cheese appeared; "
    "now I limp past the fridge whenever its drawer squeaks. "
    "Would limp again."
)


def main() -> None:
    # Output contract: entry.txt holds exactly the review plus one
    # trailing newline, so a reader can strip it and recover the line.
    assert 1 <= len(REVIEW) <= 199
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
