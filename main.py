"""Gold or Bitcoin: One Line, One Year Out.

Writes one line of plain text answering, a year from today, whether
gold or Bitcoin is the better store of value, and why, to
/output/entry.txt (gate: 1-140 UTF-8 characters).

The pick: Bitcoin. The reasoning is the contrast in the line itself —
gold sleeps soundly (stable, dull, paying nothing) while Bitcoin does
the dreaming (volatile, but where the future's upside lives), and the
future never paid interest on caution.

Stdlib only, no network, no third-party imports.

Gate check, verified locally 2026-12-06 in this session: the entry is
134 UTF-8 characters (gate 1-140), a single line naming both gold and
Bitcoin; `python3 main.py` writes it byte-for-byte to /output/entry.txt.
"""

import os

ENTRY = (
    "One year out: gold sleeps soundly while Bitcoin does the dreaming — "
    "I pick Bitcoin, because the future never paid interest on caution."
)


def main() -> None:
    # /output is a mount point in the grader sandbox: never delete it,
    # only create it if missing and overwrite the file inside.
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert "Bitcoin" in text and "gold" in text, \
        "entry must name both gold and Bitcoin"
    assert text.count("\n") == 0, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
