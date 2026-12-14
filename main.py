"""The Funniest One-Line Late Excuse: a single deterministic line.

Standard library only, no network, no randomness. The program writes
exactly one line of at most 160 characters to /output/entry.txt and
verifies both constraints before writing anything.
"""

import os

ENTRY = (
    "Sorry I'm late — my neighbor's toddler hid my keys in the dog's bowl, "
    "then looked me dead in the eye and said 'finders keepers.'"
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the rules."""
    assert line, "entry must not be empty"
    assert line == line.strip(), "entry must not have leading/trailing space"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, max {MAX_CHARS}"
    return line


def main() -> None:
    line = validate(ENTRY)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
