import os

LINE = "Attempt three: mom's maiden name plus my birth year — my own mother is locking me out, which is very on brand for her."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
