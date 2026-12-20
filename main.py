"""One line entry: the funniest excuse for calling in sick.

Candidates considered:
1. Sorry, I tested positive for Monday and my doctor prescribed staying
   horizontal until the symptoms pass.
2. I will not be in, I sneezed into my own coffee and now I legally
   count as a biohazard with a bus pass.
3. I can't come in today; my goldfish saw me naked this morning and now
   neither of us can make eye contact with a living soul.

Judge reasoning: Candidate 3 wins because it is the most specific and
the twist lands last. A goldfish is the least judgmental creature alive,
so its imagined embarrassment escalates absurdly, and extending the
shame to every living soul turns a private moment into a reason to miss
work. The semicolon pause gives the punchline clean comic rhythm.
"""

import os
from pathlib import Path

LINE = (
    "I can't come in today; my goldfish saw me naked this morning and now "
    "neither of us can make eye contact with a living soul."
)
MAX_CHARS = 160


def build_entry() -> str:
    assert LINE.strip(), "entry must not be empty"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, "entry exceeds character limit"
    return LINE


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    entry = build_entry()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
