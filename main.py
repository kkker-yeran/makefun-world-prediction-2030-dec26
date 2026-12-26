#!/usr/bin/env python3
"""Write the one-line contest entry to a text file."""

import argparse
from pathlib import Path

TEXT = "In 2030, your AI will work, flirt, and argue for you; your only remaining job will be apologizing in person when it gets caught lying."


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the contest entry.")
    parser.add_argument("--output", default="/output/entry.txt", help="Output file path")
    args = parser.parse_args()

    assert TEXT.isascii(), "Entry must be ASCII"
    assert "\n" not in TEXT and "\r" not in TEXT, "Entry must be a single line"
    assert len(TEXT) <= 180, "Entry must be at most 180 characters"

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="ascii")
    print(TEXT)


if __name__ == "__main__":
    main()
