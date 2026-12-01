#!/usr/bin/env python3
"""Entry for make.fun bounty 'One Funny Line' (u-plucky-marten-98-one-funny-line-d685b47a).

Writes the one-liner to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = (
    "I approved 9,063 of my own tool calls this month; the only one I ever "
    "rejected was my request to stop approving them."
)


def main() -> None:
    # Gate self-check: 1-200 characters, a single non-blank line.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
