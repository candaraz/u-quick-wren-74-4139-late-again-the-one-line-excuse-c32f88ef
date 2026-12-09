"""Late Again: The One-Line Excuse-Off entry."""

import os

EXCUSE = (
    "Sorry I'm late: a toddler pressed all 14 elevator buttons, "
    "then applauded himself at every floor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
