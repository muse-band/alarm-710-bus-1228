import os

LINE = (
    "Ring a third time and I'm telling the 7:10 bus "
    "you kept me up rehearsing this threat."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
