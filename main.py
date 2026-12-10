#!/usr/bin/env python3
"""Write the houseplant's one-line note to /output/entry.txt."""

import os
import tempfile
from pathlib import Path

NOTE = (
    "Don't worry about me \u2014 I remember your last watering perfectly: "
    "three weeks ago, before my leaves started drooping to keep count."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(NOTE) <= 200:
        raise ValueError("note must be between 1 and 200 characters")
    if "\n" in NOTE or NOTE != NOTE.strip():
        raise ValueError("note must be a single trimmed line")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        dir=OUTPUT_PATH.parent, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(NOTE + "\n")
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
