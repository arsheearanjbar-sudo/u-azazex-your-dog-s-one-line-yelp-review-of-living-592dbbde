"""Write the dog's one-line Yelp review to the output directory."""

import os
from pathlib import Path

REVIEW = (
    "★★★★☆ He stepped on my left paw once and cheese appeared; "
    "now I limp past the fridge whenever its drawer squeaks. "
    "Would limp again."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
