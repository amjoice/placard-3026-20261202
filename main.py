"""Placard from 3026 — make.fun entry (revised).

Emits a single-sentence museum wall card dated 3026 that explains a
2026 household object. The card is written to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (the grader uses /output).
Standard library only; fully deterministic output.
"""

import os
from pathlib import Path

PLACARD = (
    "This Roomba, c. 2026, was kept plugged into its dock so that once a day "
    "it could roll out, eat the crumbs under the sofa, bump the same chair "
    "leg eleven times, and come home to have its bin emptied by hand."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(PLACARD, encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
