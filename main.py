import os

LINE = "Away until Monday — inbox holding my place, houseplant holding a grudge; I'll apologize to both when I'm back."


def main():
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
