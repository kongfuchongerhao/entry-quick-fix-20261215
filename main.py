#!/usr/bin/env python3
"""Write the one-line entry for this bounty submission."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Done! My five-minute fix needed three days and a full rewrite, "
    "but the bug now files its own status updates."
)


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the entry constraints."""
    if not text or text.strip() != text:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} characters; limit is 140")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    return text


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(configured or "/output").expanduser()
    return directory / "entry.txt"


def main() -> None:
    text = validate(ENTRY_TEXT)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"Wrote {len(text)} characters to {destination}")


if __name__ == "__main__":
    main()
