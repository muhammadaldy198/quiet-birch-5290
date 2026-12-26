"""Write the battery's one-line excuse to the entry file."""

import os

LINE = "Mia watched you ignore my 20% warning 214 times; I'm dying at 12% and she's buying the flowers."


def main():
    assert 1 <= len(LINE) <= 140 and LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
