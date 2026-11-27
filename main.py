#!/usr/bin/env python3
"""One Line, No Deadline Met -- make.fun entry.

Writes one single-line joke giving an excuse for a missed deadline
to the harness output path. Deterministic, offline, standard library only.
"""

import os
from pathlib import Path

LINE = "I handed the work to Future Me, and Future Me has stopped answering my emails."

# Gate self-check: the brief caps the entry at 200 characters, one line,
# not only whitespace. 79 characters, single sentence, punch at the end.
assert 1 <= len(LINE) <= 200 and LINE.strip() == LINE and "\n" not in LINE


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # Local convenience copy only; never required, never fatal when the
    # repo is mounted read-only (the grader mounts it read-only).
    try:
        Path(__file__).with_name("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
