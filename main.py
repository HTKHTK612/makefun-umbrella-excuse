#!/usr/bin/env python3
"""Entry program for a make.fun one-sentence excuse contest.

Contest: Your Umbrella Broke in the Rain: One Sentence, Its Funniest Excuse
Page: https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1

The brief asks for a single sentence, no longer than 200 characters,
spoken as if the umbrella itself were explaining why it gave up.
This script stores that sentence and writes it, UTF-8 encoded and
followed by one newline, to /output/entry.txt. When that location is
not writable (for instance during a local check), it uses a nearby
output/entry.txt instead so the result can still be looked at.
"""

from pathlib import Path

# The selected sentence: 128 characters, told in the umbrella's voice.
ENTRY = (
    "I survived a hundred drizzles for you, but that sideways gust hit me "
    "mid-meeting commute and my ribs filed for early retirement."
)


def write_entry() -> Path:
    """Check the format rules, then save the sentence to disk."""
    # One line only, and inside the 200-character ceiling.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
        return primary
    except OSError:
        # Fallback for local runs where /output is unavailable.
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
