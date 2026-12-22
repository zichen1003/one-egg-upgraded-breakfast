import os

ENTRY = (
    "Crack one egg into sizzling chili crisp: lacy, crunchy edges, "
    "a molten yolk, then spoon the fiery garlicky oil over everything. "
    "Two minutes, one pan, breakfast upgraded."
)


def main():
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
