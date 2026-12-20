"""One-line text a dog would send its owner (138 of 160 characters).

Heroic barking, invoiced at exactly one treat, plus a shoe confession.
"""

from pathlib import Path

LINE = (
    "URGENT: the neighbor dog looked at our house, I barked heroically, "
    "and I require one (1) treat for saving us all. Also I sat on your shoe."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
