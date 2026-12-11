"""One-line entry: a 3-ingredient recipe that tastes expensive."""

import os
from pathlib import Path

ENTRY = (
    "400g mushrooms, 40g butter, 2 garlic cloves: dry-sear torn mushrooms "
    "in one layer 6 min untouched, butter-garlic 1 min—crisp-edged, meaty, "
    "steakhouse-rich."
)


def validate(entry: str) -> str:
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    return entry


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
