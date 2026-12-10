#!/usr/bin/env python3
"""Write one original office-life joke to /output/entry.txt.

Entry for the make.fun bounty "One-Line Office Joke: Make the Judge Laugh"
($2, https://make.fun/bounty/u-lively-pika-32-2693-one-line-office-joke-make-the-16d793b8),
by @piratedyan-02.

The joke is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: exactly one line, under 200
characters, about office life. The humour is concrete (a reply-all chain
that forgets its own question) and clean — no edge, no target.
"""

import os
from pathlib import Path

JOKE = (
    "The reply-all chain hit 47 emails before anyone noticed the original "
    "question was just asking where to order lunch."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
