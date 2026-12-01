import os

ENTRY = "The standup invite accepted itself at 8:59, the bot logged me in at 9:01, and by 9:05 my manager had assigned me the ticket I'd just dodged."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be blank"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
