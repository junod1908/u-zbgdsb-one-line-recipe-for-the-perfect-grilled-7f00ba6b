"""Write a one-line grilled cheese recipe to /output/entry.txt."""

import os

LINE = (
    "Fill 2 1.5cm potato bread slices with 60g grated fontina and 20g "
    "grated cheddar, microwave 12 sec to melt the center first, spread "
    "1 tbsp butter outside edge-to-edge, grill medium-low 3 min/side."
)


def main() -> None:
    # Gate: one line only, 1..200 characters, no trailing newline.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
