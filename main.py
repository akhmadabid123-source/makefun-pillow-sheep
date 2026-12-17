"""One-line entry: 214 Sheep, No Thanks."""

import os

ENTRY = (
    "Three a.m. and you're hugging the spare pillow again; I counted 214 sheep for you and not one of them said thanks."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
