"""Write the cold-email subject-line formula entry to /output/entry.txt."""

import os

ENTRY = (
    "Formula: [Name], found [flaw] on [company]'s [page]"
    " — screenshot + [time]-minute fix?\n"
    "Example: Maya, found a broken demo link on Northwind's pricing page"
    " — screenshot + 2-minute fix?\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
