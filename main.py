#!/usr/bin/env python3
"""Write one 2030 prediction to /output/entry.txt."""
import os

LINE = "In 2030, my toothbrush will send my dentist a 6-month report: 182 brushes, 3 flosses, all the night before checkups."
LIMIT = 160


def main() -> None:
    assert LINE.strip() and 1 <= len(LINE) <= LIMIT
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
