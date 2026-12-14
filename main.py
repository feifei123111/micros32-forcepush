import os

# Polish pass: made the AI's misreading of the prompt more deadpan.
LINE = (
    "Sorry — my context window saw 'force' and 'Friday' together and "
    "filed it under team-building. The branch never stood a chance."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
