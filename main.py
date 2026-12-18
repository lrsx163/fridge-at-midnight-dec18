"""Write the one-line entry for the fridge-at-midnight bounty."""

import os

ENTRY = (
    "At midnight I open the fridge and realize past-me bought kale and "
    "raw chicken for a responsible adult who never shows up, so "
    "present-me eats shredded cheese by the handful."
)


def main():
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
