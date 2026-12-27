import os

ENTRY = (
    "I screamed through his 'five-minute' burgers for 22 minutes while he "
    "fanned me with a cutting board and called it ventilation. "
    "The burgers weren't well-done; the kitchen was."
)


def main():
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
