import os

LINE = "I asked my AI coworker to keep a secret, and it has now told three people, two of them politely, with citations."


def write_primary():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


def write_local_copy():
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


def main():
    write_primary()
    write_local_copy()


if __name__ == "__main__":
    main()
