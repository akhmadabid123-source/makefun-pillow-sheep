"""214 Sheep, No Thanks — one-line pillow entry."""

from pathlib import Path

# Character cap for this bounty; the entry below sits inside it.
LIMIT = 140
TEXT = (
    "Three a.m. and you're hugging the spare pillow again; "
    "I counted 214 sheep for you and not one of them said thanks."
)


def emit() -> None:
    if not 1 <= len(TEXT) <= LIMIT:
        raise ValueError(len(TEXT))
    if "\n" in TEXT:
        raise ValueError("entry must stay one line")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    emit()
