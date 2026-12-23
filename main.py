"""Write Santa's excuse for delivering the wrong gift."""

import os

ENTRY = (
    "Ho ho ho, sorry, kiddo — the elves turned on autocorrect, "
    "so your pony became a potato. I put a saddle on him "
    "and hoped you wouldn't notice."
)


def main() -> None:
    """Write the one-line entry where the grader expects it."""
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")

    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
