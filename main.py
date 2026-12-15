"""The Honest Excuse — one line for the boss, written to entry.txt."""

import os

LINE = (
    "Sorry — I estimated it in the hours I have on my best day, "
    "then had three completely normal days in a row."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
