# Invent a Word We Need — entry by kiowayyy.
# Coins one new English word and writes it, with its one-line
# definition, to /output/entry.txt for the gate (1-140 chars).

import os

ENTRY = "almostalgia: nostalgia for the life you almost lived but never did."


def main() -> None:
    # The gate accepts 1-140 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
