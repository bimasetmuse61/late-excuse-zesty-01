"""The Funniest One-Line Late Excuse entry: one line, written deterministically.

Standard library only, no network. Writes the single line
(at most 160 characters) to /output/entry.txt.
"""

import os

LINE = "Sorry I'm late — my neighbor's toddler hid my keys in the dog's bowl, then looked me dead in the eye and said 'finders keepers.'"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
