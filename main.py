"""Placard from 3026 — make.fun entry.

Writes one single-sentence museum wall card (year 3026, explaining a
2026 household object) to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader
sets MAKEFUN_OUTPUT_DIR=/output). Stdlib only; deterministic.
"""

import os

PLACARD = (
    "This Roomba, c. 2026, was kept plugged into its dock so that once a day "
    "it could roll out, eat the crumbs under the sofa, bump the same chair "
    "leg eleven times, and come home to have its bin emptied by hand."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(PLACARD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
