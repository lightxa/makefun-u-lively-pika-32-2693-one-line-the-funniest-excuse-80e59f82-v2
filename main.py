"""One line: the funniest excuse for calling in sick.

Candidates considered:
1. A stomach bug excuse, believable but forgettable.
2. A locked bathroom door, physical but thin.
3. A goldfish that saw the speaker naked, leaving both unable to
   make eye contact with any living soul.

Judge reasoning: the third excuse is instantly visual, absurdly
specific, and escalates from one small witness to total social
collapse. It sounds like a confession, not a template.
"""

import os
from pathlib import Path


LINE = (
    "I can't come in today; my goldfish saw me naked this morning "
    "and now neither of us can make eye contact with a living soul."
)


def build_entry() -> str:
    """Return the final single line entry."""
    text = LINE.strip()
    assert text
    assert "\n" not in text
    assert len(text) <= 160
    assert "goldfish" in text
    return text


def output_dir() -> Path:
    """Resolve where the entry file should be written."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    entry = build_entry()
    target = output_dir() / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
