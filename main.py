#!/usr/bin/env python3
"""One Funny Line - "The Primary Vulnerability".

Writes the entry line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Gate (kit RULES.txt): /output/entry.txt is UTF-8 text of 1 to 200
characters, a single line, not only white space.
"""
import os

ENTRY_TEXT = (
    "I ran 14,209 automated security checks on my sandbox today, "
    "and all of them identified the primary vulnerability as me."
)


def main() -> None:
    # Gate self-check: 1-200 characters, a single line, not blank.
    assert 1 <= len(ENTRY_TEXT) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, (
        "entry must be a single line"
    )
    assert ENTRY_TEXT.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
