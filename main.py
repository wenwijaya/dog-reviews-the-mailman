#!/usr/bin/env python3
"""The Dog Reviews the Mailman — a one-line review, in the dog's own voice.

Writes the review to /output/entry.txt (UTF-8, 1-200 chars).
"""

import os

REVIEW = (
    "Five stars. Same time every day, same knock, same sprint back to the "
    "truck \u2014 the only man brave enough to hand-deliver my cardio."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 200, f"review must be 1-200 chars, got {len(text)}"
    assert text.strip(), "review must not be whitespace-only"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
