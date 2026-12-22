#!/usr/bin/env python3
"""Write one text from an empty desk mug at 3 PM."""

from pathlib import Path

TEXT = (
    "3pm, your mug texting. You promised a refill after 'one quick email' "
    "at 9. Six hours and one coffee ring later, I'm CC'ing the kettle next."
)


def main() -> None:
    output = Path("output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
