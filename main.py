import os

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write("My tiny plastic gears went on strike this morning because your relentless smacking finally violated their mechanical civil rights.\n")


if __name__ == "__main__":
    main()
