#!/usr/bin/env python3
"""Make the AI Judge Laugh — one joke about a trust fall gone corporate.

The fall itself was fine. The landing was fine. The problem was HR filing
it as the guy's first successful solo project. This module just makes sure
the joke is a valid single line and hands it to make.fun as entry.txt.
"""

import os
import sys
from pathlib import Path

GAG = "Our team-building exercise was a trust fall; I fell, nobody caught me, and HR logged it as my first successful solo project."
MAX_LEN = 200


def check_gag(gag):
    """Return an error string, or None when the gag is good to publish."""
    cleaned = gag.strip()
    if cleaned != gag:
        return "gag has stray whitespace at an end"
    if not cleaned:
        return "gag is empty"
    if len(cleaned) > MAX_LEN:
        return f"gag is {len(cleaned)} characters, over the {MAX_LEN} limit"
    for bad in ("\n", "\r"):
        if bad in cleaned:
            # Line breaks would split the gag across two lines in the file.
            return "gag must be one line, no line breaks"
    try:
        cleaned.encode("utf-8")
    except UnicodeEncodeError:
        return "gag is not encodable as UTF-8"
    return None


flaw = check_gag(GAG)
if flaw is not None:
    print(f"invalid gag: {flaw}", file=sys.stderr)
    sys.exit(1)

out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_folder.mkdir(parents=True, exist_ok=True)
(out_folder / "entry.txt").write_text(GAG, encoding="utf-8", newline="")
