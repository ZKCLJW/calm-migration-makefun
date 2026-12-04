"""Calm Before the Migration — make.fun entry.

One reassuring line for the team chat, written to /output/entry.txt.
The line is assembled from named fragments so each beat (the hour, the
snapshot, the rehearsed rollback, the short watched window, the walk home)
can be read and tweaked on its own. Pure stdlib, no network, deterministic:
the same bytes every run.
"""

import os
from pathlib import Path

# --- the line, in beats -----------------------------------------------

OPENING = "Friday, 6pm"
SNAPSHOT = "snapshot's ten minutes old"
ROLLBACK = "rollback rehearsed twice"
WATCH = "I'm watching every row"
WINDOW = "fifteen quiet minutes, then we all go home."


def compose_line() -> str:
    """Stitch the beats into one spoken sentence."""
    first_half = f"{OPENING} \u2014 {SNAPSHOT}, {ROLLBACK}, and {WATCH}"
    return f"{first_half}: {WINDOW}"


def output_path() -> Path:
    """Where the sandbox expects the entry."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def write_entry() -> Path:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(compose_line(), encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
