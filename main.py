"""Monday Ate My Alarm entry (C21): write the winning line to /output/entry.txt."""

import os

ENTRY = "The alarm clock fell behind the radiator at 2:44 and beeped from the void; I searched like it owed me money, found dust and one earring."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
