"""Writes the dog's one-line review of its owner to the entry file."""

import os
from pathlib import Path

# The review itself: five stars, one reheated mug of tea, crumbs included.
# The lease line is the dog's way of saying it is not going anywhere.
REVIEW = (
    "Five stars. He reheats the same mug of tea four times a day, forgets it "
    "every time, so the microwave and I take turns calling him back. "
    "Crumbs under his chair: superb. Renewing my lease."
)

MAX_CHARS = 199


def deliver(text: str) -> Path:
    """Check the line fits the gate, then write it where the grader looks."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver(REVIEW)
    print(f"wrote {len(REVIEW)} characters to {written}")
