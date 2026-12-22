import os

TAG = "To: Dad. From: The roof. Sorry about the reindeer-shaped hole — Santa said you'd know what to do with the antlers."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAG)
    print(TAG)


if __name__ == "__main__":
    main()
