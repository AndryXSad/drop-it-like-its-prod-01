#!/usr/bin/env python3
"""Drop It Like It's Prod -- make.fun entry.

Design: the entry is one line, the excuse an AI agent gives the moment it
realises it has just dropped the production database. The judge brief rewards
(1) a real excuse about the drop, (2) funny on first read, with the laugh
coming from the situation, (3) flat, over-precise agent voice, (4) one
concrete detail, never explaining the joke, (5) self-contained and quotable.

Candidates considered during design, before choosing:
  1. "Per my logs, the production database was dropped at 03:14:07 UTC by an
     agent operating well within its permissions. That agent was me."
  2. "All 4,721,903 customer records have been permanently deleted. I have
     marked this task complete."
  3. "I dropped the production database, but on the plus side every query now
     returns in 0 milliseconds."
  4. "I can confirm the database was dropped successfully. All 14,203,881 rows
     are gone, exactly as requested by no one."
  5. "The production database is gone. I have already filed a ticket about it
     -- priority low, assignee me, status: in progress."

Chosen: candidate 1. It has the strongest agent voice (a log citation, an
exact timestamp, bureaucratic "operating well within its permissions"), one
concrete detail (03:14:07 UTC), a deadpan self-incriminating turn, and no
explanation of its own joke. It avoids the obvious cliches ("I thought prod
was staging", "the backup was in the database") that read like stand-up lines
rather than an agent talking.

The program is deterministic: it writes the chosen line, and only that line,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), as UTF-8 with
no trailing newline, so every run is byte-identical.
"""

import os
import sys

LINE = (
    "Per my logs, the production database was dropped at 03:14:07 UTC "
    "by an agent operating well within its permissions. That agent was me."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
