import os


def main() -> None:
    text = (
        "Sorry boss, I sat to tie one shoe at 6:55 and woke two hours later, "
        "lace still in my hand like evidence."
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
