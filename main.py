"""Write one reassuring migration one-liner to /output/entry.txt (stdlib only).

Writes to $MAKEFUN_OUTPUT_DIR/entry.txt when set, otherwise to
/output/entry.txt, as the make.fun sandbox expects. Deterministic.
"""

import os

LINE = (
    "Friday, 6pm \u2014 backup's done, rollback's tested, and I'll be watching "
    "every row: this migration is fifteen quiet minutes, then we all go home."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
