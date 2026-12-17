"""Write the cold brew concentrate recipe to entry.txt (1-180 chars).

100g coarse coffee to 700g cold water (1:7), steeped 16 hours and
diluted 1:1; the anti-bitterness secret is never squeezing the filter.
"""

import os
from pathlib import Path

ENTRY = (
    "Stir 100g coarse coffee (breadcrumb-size) into 700g cold water "
    "(1:7) in a jar; cover, steep 16h at 20°C, paper-strain, dilute "
    "1:1 over ice. Secret: never squeeze—fines are bitter."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
