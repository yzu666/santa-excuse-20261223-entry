"""Write Santa's excuse for delivering the wrong gift."""

import os

ENTRY = (
    "Ho ho ho, sorry, kiddo — the elves outsourced to a delivery app, "
    "it gave your bike to a raccoon, so you got his acorn stash instead; "
    "I still owe him five stars and a sandwich."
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
