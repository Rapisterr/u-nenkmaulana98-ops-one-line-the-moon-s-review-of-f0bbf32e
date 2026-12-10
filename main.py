"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth after
four billion years of watching it, to /output/entry.txt.
"""

import os

LINE = "Four billion years pulling your oceans twice a day, and the species that finally looked up only wanted a selfie."


def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
