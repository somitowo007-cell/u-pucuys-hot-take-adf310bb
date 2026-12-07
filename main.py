"""Hot Take entry: write one controversial-but-true take on AI coding agents.

The program writes a single sentence (1-199 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network, deterministic.
"""

import os
from pathlib import Path

LINE = "AI coding agents don't write better code than seniors \u2014 they just make juniors ship senior-looking code nobody on the team can debug."


def main():
    # One sentence, no hedging: the take itself is the entry.
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
