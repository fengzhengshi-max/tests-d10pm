#!/usr/bin/env python3
"""tests-d10pm: writes the entry line to /output/entry.txt.

Entry for make.fun's "The Funniest 'Did You Run the Tests?' Excuse" bounty.
Python 3 stdlib only, no network, deterministic.
"""

import os
from pathlib import Path

ENTRY = "I ran them in my head. All green. The test suite itself never got the invite."


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
