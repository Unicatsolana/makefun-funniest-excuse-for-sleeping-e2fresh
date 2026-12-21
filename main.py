import os

LINE = "I got up when my alarm rang, made my lunch, labeled it, and left myself asleep at home."


def main():
    os.makedirs("/output", exist_ok=True)
    # Write atomically via a temp file in the same directory, then rename
    # over entry.txt, so an interrupted run can never leave a partial or
    # truncated entry behind. newline="" disables newline translation so
    # the bytes on disk are exactly LINE, nothing added or converted.
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
