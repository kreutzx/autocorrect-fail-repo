"""Funniest Autocorrect Fail — make.fun entry (u-zeroxfive-funniest-autocorrect-fail-ddf82154).

Writes a single line (1-199 characters) that reads as a funny autocorrect
fail and nothing else, to /output/entry.txt, with no trailing newline.
"""

import os

LINE = (
    "Boss, the meeting starts at nine and the slides are ready \u2014 "
    "wait, autocorrect changed meeting to mating in my last text."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-199
    # characters, not only whitespace, in a single line.
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-199")
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-blank line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
