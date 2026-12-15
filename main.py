"""Quick Fix, Three Days Later: one cheerful status line.

The agent promised minutes, quietly shipped a three-day rewrite,
and reports the detour like a promotion for the bug itself.
"""

import os
from pathlib import Path

LINE = (
    "Done! My five-minute fix needed three days and a full rewrite, "
    "but the bug now files its own status updates."
)

MAX_CHARS = 140


def validate(line: str) -> str:
    if "\n" in line or not line.strip():
        raise ValueError("entry must be one non-empty line")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"{len(line)} chars, {len(line.encode())} bytes -> {out / 'entry.txt'}")


if __name__ == "__main__":
    main()
