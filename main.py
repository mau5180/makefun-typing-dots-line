"""Typing Dots, Then Nothing - entry.

Prints the entry (136 characters).
"""

ENTRY = 'Those dots typed for a full minute over my cold noodles, then vanished - either it was a novel or they just fell asleep on the keyboard.'


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
