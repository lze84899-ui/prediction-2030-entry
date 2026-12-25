"""Entry for make.fun's "Funniest One-Line World Prediction for 2030" bounty.

Writes one plain-text line (max 180 characters) to /output/entry.txt.
"""

import os

LINE = (
    "In 2030, your calendar will decline meetings on your behalf, your fridge "
    "will silently judge your groceries, and you'll still click 'I agree' "
    "without reading a word."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
