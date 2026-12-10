"""The Houseplant's Long Memory — make.fun entry.

Writes one line to /output/entry.txt: the note a neglected houseplant
leaves for the person who forgot to water it. Polite on the surface,
cutting underneath, with one concrete detail of plant life.
"""

import os

ENTRY_LINE = (
    "No rush \u2014 I've only been practising my dramatic droop "
    "since Tuesday. The soil misses you more than I do."
)

MAX_CHARS = 200


def main() -> None:
    line = ENTRY_LINE.strip()

    if not line:
        raise ValueError("entry line must not be empty")

    if not line.strip():
        raise ValueError("entry line must not be only whitespace")

    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )

    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")

    os.makedirs("/output", exist_ok=True)

    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

    print(f"wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
