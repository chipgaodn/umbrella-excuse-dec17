"""Umbrella excuse: witness protection in the café stand."""

from pathlib import Path

ENTRY = (
    "I didn't vanish — I entered witness protection in the café stand, "
    "where fourteen identical black umbrellas swore the wind could never "
    "pick me out of the lineup."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    assert "http" not in ENTRY
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
