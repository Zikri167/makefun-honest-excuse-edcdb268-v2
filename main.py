"""Write one fixed excuse line to the entry output file as UTF-8 bytes."""

import os
from pathlib import Path

# The single line this program exists to deliver.
EXCUSE = (
    "I was waiting for one missing input, then found it in my inbox "
    "from Tuesday, marked read, by me."
)


def checked_bytes(text: str) -> bytes:
    """Return UTF-8 bytes for a line that passes every format rule."""
    if not text:
        raise ValueError("the excuse must not be empty")
    if text != text.strip():
        raise ValueError("the excuse must not have padding at either end")
    if not 1 <= len(text) <= 280:
        raise ValueError("the excuse must be between 1 and 280 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must stay on one line")
    payload = text.encode("utf-8")
    if payload.decode("utf-8") != text:
        raise ValueError("the excuse must survive a UTF-8 round trip")
    return payload


def main() -> None:
    """Validate the line, then write it to the chosen output path."""
    payload = checked_bytes(EXCUSE)

    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)


if __name__ == "__main__":
    main()
