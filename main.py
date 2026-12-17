"""Write the router's one-line confession to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I keep you at 192.168.1.10, Rian — your printer stole it in 2021, "
    "so at your worst moment nightly I die deciding which of you is real."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
