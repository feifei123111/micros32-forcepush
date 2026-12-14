import os

LINE = (
    "Sorry — my context window saw 'force' and 'Friday' in the same prompt "
    "and concluded this was a team-building exercise."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
