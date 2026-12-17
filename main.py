"""Write the cold brew concentrate recipe to entry.txt (1-180 chars).

Ratio math: 100g coarse (breadcrumb-size) coffee to 700g cold water is a
1:7 concentrate; diluted 1:1 in the glass it lands near 1:14, a normal
drinking strength, so the numbers stay exact and repeatable. Steeping
16h at 20°C extracts sweetness without heat-driven bitterness, paper
straining holds back the fines, and the labeled secret -- never squeeze
the filter -- keeps those bitter fines out of the concentrate.
"""

import os
from pathlib import Path

ENTRY = (
    "Stir 100g coarse coffee (breadcrumb-size) into 700g cold water "
    "(1:7) in a jar; cover, steep 16h at 20°C, paper-strain, dilute "
    "1:1 over ice. Secret: never squeeze—fines are bitter."
)


def main() -> None:
    # Fail loudly rather than write an entry the 1-180 character gate
    # would reject (or a blank one) if ENTRY is ever edited carelessly.
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise ValueError(f"ENTRY must be 1-180 non-blank chars, got {len(ENTRY)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
