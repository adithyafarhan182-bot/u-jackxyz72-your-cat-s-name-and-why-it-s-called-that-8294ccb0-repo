"""Write the one-line cat-name entry for the make.fun bounty."""

from pathlib import Path

ENTRY = (
    "Snooze, because he learned to swat my alarm silent, then sits on my "
    "chest exactly nine minutes later; he isn't my backup alarm—he's the "
    "snooze button, with whiskers."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {OUTPUT})")


if __name__ == "__main__":
    main()
