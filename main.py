"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

ENTRY_TEXT = (
    "100g coarse coffee (sea-salt size) + 500g cold water in a jar. "
    "Stir 30s, cover, steep 12h room temp, paper-strain. "
    "Dilute 1:2 with water. "
    "Secret: don't squeeze grounds—bitterness."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
