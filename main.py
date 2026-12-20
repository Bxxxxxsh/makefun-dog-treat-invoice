"""Text message from a dog, kept within 160 characters.

The dog reports a heroic defence of the house, invoices exactly
one treat for the service, and then confesses to sitting on a shoe.
Urgency first, accounting second, shoe honesty last.
"""

from pathlib import Path

CHARACTER_LIMIT = 160
TREATS_OWED = 1
ALERT = "URGENT: the neighbor dog looked at our house, I barked heroically"
INVOICE = f"and I require one ({TREATS_OWED}) treat for saving us all"
CONFESSION = "Also I sat on your shoe"
LINE = f"{ALERT}, {INVOICE}. {CONFESSION}."


def build_entry_text() -> str:
    """Return the dog's one line, checked against the limit."""
    text = LINE.strip()
    assert len(text) <= CHARACTER_LIMIT, len(text)
    assert text.count("treat") == 1
    assert "\n" not in text
    return text


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(build_entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
