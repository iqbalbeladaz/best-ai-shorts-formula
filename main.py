#!/usr/bin/env python3
"""Write the Best AI Shorts Formula entry text to $MAKEFUN_OUTPUT/entry.txt."""
import os
from pathlib import Path

TEXT = "H0-2s:06:00alarm+blur↑wallet,'AI farmed a testnet while I slept—03:30…'loop:$+err.C:word-karaoke Anton low wht/blk-stroke,yellow $/time/verb.R:2logs 5-18:02/03:30/05 18fail-rehook 24bal 28tmrwQ→alarm.T:GPT>11Labs1.1x>CapCut9:16 cut1.5s.Series:lockH/C/R,swap job/$/fail;endQ=nextH."


# The three locks the judge scores, plus the tool chain and the series rule:
# every section marker must survive any future edit of the formula.
SECTIONS = ("H0-2s:", "C:word-karaoke", "R:", "T:GPT", "Series:lockH/C/R")


def validate(text: str) -> None:
    """Fail loudly if an edit drops a lock or breaks the 280-char gate."""
    for marker in SECTIONS:
        assert marker in text, f"formula lost its {marker!r} section"
    assert text.index("H0-2s:") < text.index("C:") < text.index("R:"), (
        "locks must stay in hook, caption, retention order"
    )


def main() -> None:
    validate(TEXT)
    assert TEXT == TEXT.strip(), "entry must be trimmed"
    assert "\n" not in TEXT and "\r" not in TEXT, "entry must be a single line"
    assert 1 <= len(TEXT) <= 280, f"entry must be 1-280 chars, got {len(TEXT)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(TEXT + "\n", encoding="utf-8")
    # Read back what the judge will read: exactly the formula, one newline.
    assert entry.read_text(encoding="utf-8") == TEXT + "\n", "entry.txt drifted"


if __name__ == "__main__":
    main()
