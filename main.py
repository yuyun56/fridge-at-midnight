import os

LINE = (
    "I opened the fridge at midnight for water and found my leftovers "
    "holding an intervention, led by a cheesecake that had prepared remarks."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
