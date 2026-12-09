"""Late Again: The One-Line Excuse-Off entry, build-ahead version."""

import os

EXCUSE = (
    "Sorry I'm late: I crossed a wedding shoot and now I'm grinning in "
    "30 strangers' photos, coffee in hand, like I was invited."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
