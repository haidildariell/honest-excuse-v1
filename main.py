"""The Honest Excuse — one honest line, written to the output file."""

import os

LINE = (
    "Sorry, I ran out of steam at 4pm, ate the second packet of the "
    "cartoon-badger biscuits from the kitchen, and discovered they were "
    "not, in fact, a second wind."
)


OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "./entry.txt"


def write_line(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    # Primary destination first; the local copy is a best-effort fallback
    # so the entry still lands somewhere readable if /output is absent.
    for candidate in (OUTPUT_PATH, FALLBACK_PATH):
        try:
            write_line(candidate)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
