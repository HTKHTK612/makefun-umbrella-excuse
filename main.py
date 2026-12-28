"""make.fun Minis entry: Your Umbrella Broke in the Rain.

Writes the umbrella's one-sentence excuse to /output/entry.txt (UTF-8,
single line, single trailing newline). If /output cannot be created or
written (e.g. when running locally outside the judging environment),
falls back to ./output/entry.txt next to this file for inspection.

Contest: https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1
Limit: one sentence, at most 200 characters, in the umbrella's own voice.
"""

from pathlib import Path

# The confirmed entry sentence (128 characters, single line).
ENTRY = (
    "I survived a hundred drizzles for you, but that sideways gust hit me "
    "mid-meeting commute and my ribs filed for early retirement."
)


def write_entry() -> Path:
    """Validate the entry format, then write it with a local fallback."""
    # Guard the contest format before writing anything:
    # exactly one line, and no more than 200 characters.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
        return primary
    except OSError:
        # Local fallback: keep the same relative layout for inspection.
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
