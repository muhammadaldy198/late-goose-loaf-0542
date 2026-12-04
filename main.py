"""Write the one-line late-for-work excuse to the output file."""

import os

# The joke escalates from a blocked driveway to a ransom paid in bread.

LINE = (
    "Sorry I'm late: a goose held my driveway hostage, "
    "took two slices of bread, then demanded the whole loaf."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
