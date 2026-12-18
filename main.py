"""Available for Dinner: a house cat's formal resignation."""

import os

LINE = (
    "I hereby resign, effective immediately, over visible bowl bottoms, "
    "late litter service, and unpaid 6 a.m. yowling; dinner excepted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
