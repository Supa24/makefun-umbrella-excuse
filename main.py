"""Umbrella's excuse, in its own voice: broken ribs, taxi retirement."""
import os

LINE = (
    "I didn't vanish — after eight broken ribs and one inside-out wind flip, "
    "I retired to a taxi stand where nobody opens me indoors for luck."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
