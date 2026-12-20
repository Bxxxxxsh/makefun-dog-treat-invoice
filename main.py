"""The Funniest Text Your Dog Would Send You.

A dog invoices one treat for heroic barking at the neighbor dog, then confesses about the shoe.
"""

from pathlib import Path

LINE = (
    'URGENT: the neighbor dog looked at our house, I barked heroically, and I require one (1) treat for saving us all. Also I sat on your shoe.'
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
