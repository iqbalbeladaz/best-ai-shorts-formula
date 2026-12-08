#!/usr/bin/env python3
"""Write the Best AI Shorts Formula entry text to $MAKEFUN_OUTPUT/entry.txt."""
import os
from pathlib import Path

TEXT = "H0-2s:06:00alarm+blur↑wallet,'AI farmed a testnet while I slept—03:30…'loop:$+err.C:word-karaoke Anton low wht/blk-stroke,yellow $/time/verb.R:2logs 5-18:02/03:30/05 18fail-rehook 24bal 28tmrwQ→alarm.T:GPT>11Labs1.1x>CapCut9:16 cut1.5s.Series:lockH/C/R,swap job/$/fail;endQ=nextH."


def main() -> None:
    assert TEXT == TEXT.strip(), "entry must be trimmed"
    assert "\n" not in TEXT and "\r" not in TEXT, "entry must be a single line"
    assert 1 <= len(TEXT) <= 280, f"entry must be 1-280 chars, got {len(TEXT)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
