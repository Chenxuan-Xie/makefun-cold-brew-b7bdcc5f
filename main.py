"""Cold brew concentrate recipe entry for make.fun.

The bounty asks for a repeatable cold brew concentrate recipe in
at most 180 characters: exact grams of coffee and water, a grind
cue, steep time, a dilution ratio, and one pro secret against
bitterness. Precision matters more than poetry here, so every
number is stated plainly and the secret earns its characters.
"""

from pathlib import Path

ENTRY = (
    "200g coarse coffee (sea-salt grind) + 1000g filtered 20°C "
    "water (1:5), steep 16h, strain; dilute 1:1 over ice. Secret: "
    "0.5g salt, never squeeze grounds—bitterness stays out."
)

MAX_CHARS = 180


def validate(entry: str) -> None:
    """Check the entry against the bounty constraints."""
    assert entry, "entry must not be empty"
    assert entry == entry.strip(), "no leading/trailing whitespace"
    for token in ("200g", "1000g", "16h", "1:1"):
        assert token in entry, f"recipe must state {token}"
    assert "\n" not in entry, "entry must be a single line"
    assert "\r" not in entry, "entry must be a single line"
    assert len(entry) <= MAX_CHARS, (
        f"entry is {len(entry)} chars, cap is {MAX_CHARS}"
    )


def write_entry(entry: str) -> Path:
    """Write the entry, preferring /output and falling back locally."""
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        path = output_dir / "entry.txt"
        path.write_text(entry + "\n", encoding="utf-8")
        return path
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
        path = output_dir / "entry.txt"
        path.write_text(entry + "\n", encoding="utf-8")
        return path


def main() -> None:
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {path})")


if __name__ == "__main__":
    main()
