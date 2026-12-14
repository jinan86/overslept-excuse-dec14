"""Write the one-line overslept excuse entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "My 6 a.m. alarm rang in my dream and I snoozed it there, "
    "so real life never got a turn."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(char) < 32 for char in text):
        raise ValueError("entry must not contain control characters")
    # Confirm the text round-trips cleanly as UTF-8.
    text.encode("utf-8").decode("utf-8")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
