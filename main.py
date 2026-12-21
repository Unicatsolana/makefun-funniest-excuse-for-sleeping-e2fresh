import os

LINE = "I got up when my alarm rang, made my lunch, labeled it, and left myself asleep at home."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
